"""Original stdlib-only hybrid BM25F search router for UnityArtVault.

Indexes four local sources in one call without copying external files:
  1. native         - Curated 12-pillar Unity 6 URP, Blender, PBR, PSX, rig, VFX,
                      audio, QA, Gameplay/C#, Game/Level Design, UI/UX/Accessibility,
                      Profiling/Testing, and Indie Production/Playtesting/Steam/AI Craft notes
  2. upstream:*     - Open-source SKILL.md packs cloned under _upstream/ (read-only)
  3. unity-official - Installed official Unity plugin reference skills (in place)
  4. lihfolk-local  - Optional read-only lookup into engine-agnostic LihFolk Vault V2 folders

Usage:
  python3 _tools/vault.py "wet asphalt puddle shader"
  python3 _tools/vault.py --paths -k 6 "humanoid rig export"
  python3 _tools/vault.py --source native "trim sheet"
  python3 _tools/vault.py --json "psx fog"
  python3 _tools/vault.py --sections "PSX Rainy Night Lighting and Fog"
  python3 _tools/vault.py --read "PSX Rainy Night Lighting and Fog" "Fog"
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import os
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any

DEFAULT_VAULT_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_UNITY_REFS = Path.home() / ".gemini/config/plugins/unity/skills/using-unity/references"
DEFAULT_LIHFOLK_ROOT = Path.home() / "Documents/LihFolk/LihFolk Vault V2/LihFolk Vault V2"

LIHFOLK_ALLOWED_DIRS = (
    "05 UI and UX",
    "06 World Building and Art",
    "07 Lighting VFX and Audio",
    "08 Animation",
    "14 3D Modeling",
    "17 Pipelines",
    "18 Rigs and Skeletons",
    "19 Concept Sheets",
    "33 Level Design",
    "34 Procedural Generation",
    "40 Game Math",
    "42 Accessibility and Inclusive Design",
    "43 Genre Systems End to End",
    "44 Materials and Surfaces",
    "45 Procedural Blender Assets",
    "46 Resource Library",
    "47 Game Feel and Juice",
)

SKIP_NATIVE_ROOT_FILES = {"000 Home.md", "INDEX_SLIM.md", "SYMPTOMS.md", "README.md", "AGENTS.md"}
SKIP_NATIVE_DIRS = {"_upstream", "_tools", "skills", "agents", "rules", "playbooks"}
TLDR_START = "<!-- tldr:start -->"
TLDR_END = "<!-- tldr:end -->"

FIELD_WEIGHTS = {
    "title": 4.2,
    "tags": 2.6,
    "tldr": 2.2,
    "heads": 1.4,
    "body": 0.45,
    "sym": 2.8,
}
SOURCE_BOOST = {
    "native": 1.25,
    "unity-official": 1.15,
}
K1 = 1.2
B = 0.75

EN_STOPWORDS = set(
    "a an and are as at be but by can do does for from get got how i if in into is it its "
    "make me my not of on or our so some that the then there this to too up use using very "
    "want way we what when where which while who why will with without you your".split()
)
RU_STOPWORDS = set(
    "и в во не что он на я с со как а то все она так его но да ты к у же вы за бы по только "
    "ее мне было вот от меня еще нет о из ему теперь когда даже ну вдруг ли если уже или ни "
    "быть был него до вас нибудь опять уж вам ведь там потом себя ничего ей может они тут где "
    "есть надо ней для мы тебя их чем была сам чтоб без будто чего раз тоже себе под будет ж "
    "тогда кто этот того потому этого какой совсем ним здесь этом один почти мой тем чтобы нее "
    "сейчас были куда зачем всех никогда можно при наконец два об другой хоть после над больше "
    "тот через эти нас про всего них какая много разве три эту моя впрочем хорошо свою этой "
    "перед иногда лучше чуть том нельзя такой им более всегда конечно всю между это".split()
)
STOPWORDS = EN_STOPWORDS | RU_STOPWORDS

KEEP_SHORT_TOKENS = {
    "ui", "ux", "ai", "gc", "di", "gi", "ik", "rt", "ao", "uv",
    "2d", "3d", "1k", "2k", "4k", "wl", "ta", "gd", "ld", "qa", "mg",
}

RE_CSHARP = re.compile(r"(?<![A-Za-z0-9_])c#(?![A-Za-z0-9_])", re.I)
RE_CPP = re.compile(r"(?<![A-Za-z0-9_])c\+\+(?![A-Za-z0-9_])", re.I)
RE_DOTNET = re.compile(r"(?<![A-Za-z0-9_])\.net(?![A-Za-z0-9_])", re.I)
TOKEN_RE = re.compile(r"\d+\.\d+(?:\.\d+)?|\d+[A-Za-z]+|[A-Za-z][A-Za-z0-9]*|[А-Яа-я]+|\d+")
CAMEL_SPLIT_RE = re.compile(r"[A-Z]+(?![a-z])|[A-Z]?[a-z]+|\d+")
DIGIT_ALPHA_RE = re.compile(r"^(\d+)([A-Za-z]+)$")

RU_SUFFIXES = (
    "ами", "ями", "ого", "его", "ому", "ему", "ими", "ыми", "ость", "ение", "ание",
    "ов", "ев", "ей", "ам", "ям", "ах", "ях", "ом", "ем", "ой", "ий", "ый", "ая",
    "яя", "ое", "ее", "ые", "ие", "ую", "юю", "ть", "а", "я", "у", "ю", "е", "и",
    "ы", "о", "ь",
)

NON_UNITY_ENGINE_DIRS = {
    "ebitengine",
    "godot",
    "other-engines",
    "unreal",
    "web-engines",
}
NON_UNITY_SKILL_PREFIXES = (
    "godot-",
    "unreal-",
    "roblox-",
    "bevy-",
    "defold-",
    "love2d-",
    "pygame-",
    "phaser-",
    "threejs-",
    "pixijs-",
    "playcanvas-",
    "babylon-",
    "gamemaker-",
    "ebitengine-",
    "monogame-",
    "pico8-",
    "rpgmaker-",
    "renpy-",
    "construct-",
    "gdevelop-",
    "raylib-",
    "web-",
)

STEM_OVERRIDES = {
    "profiling": "profiler",
    "profiler": "profiler",
    "profilers": "profiler",
    "profiled": "profiler",
    "profiles": "profile",
    "profile": "profile",
    "cached": "cache",
    "caching": "cache",
    "caches": "cache",
    "shading": "shade",
    "shaded": "shade",
    "shades": "shade",
    "baking": "bake",
    "baked": "bake",
    "bakes": "bake",
    "scaling": "scale",
    "scaled": "scale",
    "scales": "scale",
    "merging": "merge",
    "merged": "merge",
    "merges": "merge",
    "parsing": "parse",
    "parsed": "parse",
    "parses": "parse",
    "framing": "frame",
    "framed": "frame",
    "frames": "frame",
    "texturing": "texture",
    "textured": "texture",
    "textures": "texture",
    "animating": "animate",
    "animated": "animate",
    "prototyping": "prototype",
    "prototyped": "prototype",
    "prototypes": "prototype",
    "scoping": "scope",
    "scoped": "scope",
    "scopes": "scope",
    "pacing": "pace",
    "paced": "pace",
    "tuning": "tune",
    "tuned": "tune",
    "tunes": "tune",
    "saving": "save",
    "saved": "save",
    "saves": "save",
    "coding": "code",
    "coded": "code",
    "codes": "code",
    "atlases": "atlas",
    "canvases": "canvas",
    "прогрев": "прогрев",
}

SYNONYMS = {
    # Immersion, art direction, UI motion and project continuity.
    "страшный": ["horror", "suspense", "tension"],
    "страшно": ["horror", "suspense", "tension"],
    "скример": ["horror", "suspense"],
    "цвета": ["color", "palette"],
    "оттенок": ["tint", "palette"],
    "плашки": ["fills", "borders"],
    "профилирование": ["profiling", "profiler"],
    "памяти": ["memory"],
    "заливает": ["fills", "заливка", "background"],
    "фоном": ["fills", "background"],
    "желтизна": ["yellow", "tint", "cast", "palette"],
    "желтит": ["yellow", "tint", "cast"],
    "желтый": ["yellow", "cast"],
    "янтарный": ["amber", "tint"],
    "обводка": ["uistroke", "outline", "borders"],
    "уистроук": ["uistroke", "outline"],
    "заливка": ["fills", "surface"],
    "градиент": ["gradients", "fills"],
    "рамки": ["borders", "uistroke"],
    "фейд": ["fade", "motion"],
    "блики": ["glint", "sheen"],
    "блик": ["glint", "sheen"],
    "фэйд": ["fade", "motion"],
    "перегруженный": ["excessive", "clutter"],
    "палитра": ["palette", "color"],
    "эстетика": ["aesthetic", "identity"],
    "айдентика": ["identity", "aesthetic"],
    "композиция": ["composition", "focal"],
    "взгляд": ["gaze", "eyes"],
    "микроанимации": ["microanimation", "idle"],
    "инерция": ["inertia", "secondary", "motion"],
    "эмбиент": ["soundscape", "ambience"],
    "тишина": ["silence", "emotional", "sound"],
    "хоррор": ["horror", "suspense"],
    "страх": ["horror", "tension"],
    "погружение": ["sensory", "immersion"],
    "нарратив": ["narrative", "storytelling"],
    "сюжет": ["narrative", "storytelling"],
    "тайник": ["secret", "discovery"],
    "секрет": ["secret", "discovery"],
    "загадка": ["curiosity", "discovery"],
    "выбор": ["choice", "consequences"],
    "последствия": ["consequences", "choice"],
    "подсказка": ["adaptive", "hints"],
    "туториал": ["tutorial", "hints"],
    "диздок": ["gdd", "living", "document"],
    "документация": ["documentation", "gdd"],
    "матрица": ["matrix", "mechanics"],
    "контекст": ["handoff", "continuity"],
    "чат": ["handoff", "continuity"],
    "handoff": ["continuity", "project"],
    "glare": ["glint", "sheen"],
    "yellow": ["cast", "tint"],
    "uistroke": ["outline", "fills", "borders"],
    "glint": ["sheen", "fade"],
    "нарративный": ["storytelling", "narrative"],
    # Player control, traversal, diegetic devices and visual production.
    "стиль": ["style", "art", "direction"],
    "фото": ["photo", "reference", "screenshot"],
    "проще": ["shortcuts", "execution"],
    "лифт": ["elevator", "agency", "embodiment", "buttons"],
    "elevator": ["лифт", "agency"],
    "lift": ["elevator", "agency"],
    "бекрумс": ["elevator", "embodiment"],
    "интерактивность": ["interactivity", "agency", "affordance"],
    "субъектность": ["agency", "choice"],
    "кнопка": ["button", "interaction", "affordance"],
    "переключатель": ["switch", "interaction", "systemic"],
    "взаимодействие": ["interaction", "systemic", "affordance"],
    "катсцена": ["cutscene", "cinematic", "pacing"],
    "cutscene": ["катсцена", "cinematic"],
    "ролик": ["cutscene", "cinematic"],
    "монтаж": ["montage", "cinematic"],
    "пропуск": ["skip", "transition"],
    "темп": ["pacing", "downtime"],
    "ожидание": ["waiting", "downtime"],
    "downtime": ["dead", "time", "pacing"],
    "самокат": ["scooter", "traversal"],
    "поездка": ["travel", "traversal"],
    "маршрут": ["route", "traversal"],
    "скучный": ["boring", "dead", "time"],
    "скучно": ["boring", "traversal"],
    "нудный": ["boring", "downtime"],
    "дорога": ["travel", "traversal"],
    "комп": ["computer", "desktop"],
    "компьютер": ["computer", "desktop", "diegetic"],
    "ос": ["desktop", "operating", "system"],
    "терминал": ["terminal", "device"],
    "программа": ["app", "desktop"],
    "референс": ["reference", "research"],
    "мудборд": ["moodboard", "reference", "gathering"],
    "скриншот": ["screenshot", "capture"],
    "сравнить": ["comparison", "recapture"],
    "сравнение": ["comparison", "recapture"],
    "стилистика": ["style", "art", "direction"],
    "шрифт": ["typography", "font"],
    "votv": ["voices", "void", "ui", "style"],
    "ассет": ["asset"],
    "ассетшит": ["asset", "sheet", "concept"],
    "концепт": ["concept", "sheet"],
    "заглушка": ["placeholder", "blockout"],
    "кубы": ["placeholder", "blockout"],
    "блоки": ["placeholder", "blockout"],
    "placeholder": ["заглушка", "blockout"],
    "упрощает": ["shortcuts", "scope", "cutting"],
    "упрощение": ["shortcuts", "scope", "cutting"],
    "халтура": ["execution", "shortcuts", "quality"],
    "недоделки": ["execution", "shortcuts", "quality"],
    "ps1": ["psx", "retro", "dither", "vertex"],
    "psx": ["ps1", "retro", "dither", "affine"],
    "warp": ["affine", "tessellation", "subdivide"],
    "swim": ["affine", "tessellation", "warp"],
    "shimmer": ["mipmap", "bilinear", "moire", "sparkle"],
    "pink": ["magenta", "urp", "shader"],
    "magenta": ["pink", "urp", "shader"],
    "glossy": ["smoothness", "roughness", "pbr"],
    "shiny": ["smoothness", "roughness", "metallic"],
    "sideways": ["rotation", "axis", "forward", "fbx"],
    "huge": ["scale", "unit", "fbx"],
    "float": ["pivot", "ground", "root"],
    "sound": ["audio", "sfx", "wav", "mixer"],
    "synth": ["synthesis", "audioclip", "policy"],
    "rain": ["wet", "puddle", "particle", "weather"],
    "fog": ["atmosphere", "visibility", "clip"],
    "foliage": ["leaf", "canopy", "alpha", "card", "vegetation"],
    "bush": ["foliage", "alpha", "card"],
    "vegetation": ["foliage", "alpha", "card", "canopy"],
    "rig": ["humanoid", "bone", "armature", "rigify"],
    "elbow": ["joint", "loop", "topology", "deformation"],
    "knee": ["joint", "loop", "topology", "deformation"],
    "lag": ["performance", "fps", "overdraw", "lod"],
    "fps": ["performance", "budget", "draw", "lod"],
    "score": ["rubric", "qa", "critique", "blind"],
    "geonodes": ["geometry", "nodes", "procedural", "blender"],
    "uitk": ["toolkit", "uxml", "uss", "panel", "ui"],
    "uxml": ["toolkit", "uss", "ui", "panel"],
    "uss": ["toolkit", "uxml", "ui", "stylesheet"],
    "ugui": ["canvas", "ui", "recttransform"],
    "cinemachine": ["camera", "blend", "impulse", "deoccluder"],
    "navmesh": ["navigation", "agent", "pathfinding", "ai"],
    "hfsm": ["state", "machine", "fsm", "transition"],
    "fsm": ["state", "machine", "hfsm"],
    "goap": ["ai", "planner", "behavior", "utility"],
    "profiler": ["profiling", "performance", "frame", "gc", "memory", "renderdoc"],
    "gc": ["garbage", "allocation", "memory", "profiler"],
    "renderdoc": ["gpu", "frame", "debugger", "profiler", "draw"],
    "utf": ["test", "framework", "editmode", "playmode", "nunit"],
    "hitstop": ["feel", "juice", "combat", "freeze", "impact"],
    "coyote": ["jump", "platformer", "buffer", "movement", "feel"],
    "juice": ["feel", "feedback", "shake", "hitstop"],
    "greybox": ["blockout", "probuilder", "level", "metrics"],
    "blockout": ["greybox", "probuilder", "level", "metrics"],
    "a11y": ["accessibility", "wcag", "xag", "subtitles", "contrast"],
    "wcag": ["accessibility", "contrast", "xag", "ui"],
    "xag": ["accessibility", "wcag", "xbox", "subtitles"],
    "ftue": ["onboarding", "tutorial", "ux", "hud"],
    "apv": ["probe", "volumes", "lighting", "gi", "urp"],
    "rendergraph": ["render", "graph", "urp", "pass", "recordrendergraph"],
    "overdraw": ["rendering", "debugger", "particle", "transparent", "urp"],
    "lufs": ["lkfs", "loudness", "audio", "mixer", "ducking"],
    "lkfs": ["lufs", "loudness", "audio", "mixer"],
    "asmdef": ["assembly", "definition", "architecture", "compile"],
    "save": ["serialization", "persistence", "atomic", "cloud", "сохранение"],
    # Missing EN domain shorthands and EN -> RU bridges
    "urp": ["render", "pipeline", "shader", "lighting", "hdrp"],
    "hdrp": ["urp", "render", "pipeline", "lighting"],
    "lod": ["lodgroup", "mesh", "culling", "distance", "optimization"],
    "pbr": ["albedo", "metallic", "smoothness", "roughness", "mask"],
    "vcontainer": ["di", "injection", "architecture", "scope"],
    "unitask": ["awaitable", "async", "coroutine", "csharp"],
    "awaitable": ["async", "unitask", "cancellation", "csharp"],
    "addressables": ["memory", "bundle", "asset", "profiler"],
    "probuilder": ["greybox", "blockout", "level", "metrics"],
    "csharp": ["architecture", "asmdef", "scriptableobject", "awaitable"],
    "steam": ["wishlist", "capsule", "next", "fest", "demo", "marketing", "store", "стим"],
    "wishlist": ["steam", "marketing", "capsule", "conversion", "demo", "вишлист", "вишлисты"],
    "playtest": ["critique", "onboarding", "retention", "telemetry", "feedback", "roast", "плейтест", "прожарка"],
    "roast": ["critique", "playtest", "failure", "review", "прожарка"],
    "warmup": ["progrev", "production", "scope", "reference", "прогрев"],
    "grok": ["vocabulary", "mental", "models", "xkoster", "грокать"],
    "scope": ["production", "warmup", "prototype", "finishing", "polish", "скоуп"],
    "marketing": ["steam", "wishlist", "capsule", "demo", "publisher", "shorts", "tiktok", "маркетинг"],
    "demo": ["steam", "playtest", "median", "wishlist", "itch", "демо"],
    "publisher": ["pitch", "deck", "revshare", "funding", "business", "self", "издатель", "паблишер"],
    "slop": ["ai", "craft", "disclosure", "capsule", "backlash", "слоп", "нейрообложка"],
    "capsule": ["steam", "thumbnail", "ctr", "hook", "store", "капсула", "нейрообложка"],
    "roguelike": ["roguelite", "meta", "loop", "synergy", "progression", "рогалик"],
    "pitch": ["publisher", "deck", "budget", "roadmap", "business", "питч"],
    # Russian -> English bilingual bridges (Xkoster / Pillar 12 + core Pillars 01-11)
    "геймдизайн": ["game", "design", "loop", "mechanics", "balance", "xkoster"],
    "баланс": ["balance", "economy", "tuning", "spreadsheet", "edps", "ehp", "rng"],
    "луп": ["loop", "core", "meta", "synergy", "progression"],
    "боевка": ["combat", "frame", "hitstop", "melee", "telegraph"],
    "прототип": ["prototype", "greybox", "mvp", "validation", "hook"],
    "удержание": ["retention", "onboarding", "ftue", "pacing", "median"],
    "маркетинг": ["marketing", "steam", "wishlist", "capsule", "demo", "shorts"],
    "стим": ["steam", "wishlist", "store", "capsule", "next", "fest", "demo"],
    "вишлист": ["wishlist", "steam", "marketing", "conversion", "capsule"],
    "капсула": ["capsule", "steam", "thumbnail", "ctr", "hook"],
    "издатель": ["publisher", "pitch", "deck", "revshare", "funding", "business"],
    "паблишер": ["publisher", "pitch", "deck", "revshare", "funding", "business"],
    "питч": ["pitch", "publisher", "deck", "budget", "business"],
    "демо": ["demo", "steam", "playtest", "median", "itch"],
    "плейтест": ["playtest", "critique", "onboarding", "feedback", "failure", "roast"],
    "прожарка": ["roast", "critique", "playtest", "failure", "review"],
    "скоуп": ["scope", "production", "finishing", "warmup", "prototype"],
    "прогрев": ["warmup", "progrev", "production", "reference", "genre"],
    "полишинг": ["polish", "feel", "juice", "production", "finishing"],
    "геймфил": ["feel", "juice", "hitstop", "feedback", "shake"],
    "сочность": ["juice", "feel", "feedback", "hitstop", "vfx"],
    "грейбоксинг": ["greybox", "blockout", "probuilder", "level", "metrics"],
    "блокаут": ["blockout", "greybox", "probuilder", "level", "metrics"],
    "пейсинг": ["pacing", "encounter", "sawtooth", "curve", "arena"],
    "телеграфирование": ["telegraph", "combat", "feedback", "windup", "audio"],
    "диегетический": ["diegetic", "ui", "hud", "onboarding", "vocabulary"],
    "грокать": ["grok", "vocabulary", "mental", "models", "xkoster"],
    "каргокульт": ["cargo", "cult", "loop", "synergy", "upgrade"],
    "рогалик": ["roguelike", "roguelite", "meta", "progression", "synergy"],
    "ии": ["ai", "slop", "craft", "disclosure", "vibe"],
    "слоп": ["slop", "ai", "craft", "disclosure", "capsule", "backlash"],
    "нейрообложка": ["capsule", "ai", "slop", "steam", "craft"],
    "вайбкодинг": ["vibe", "coding", "ai", "craft", "architecture"],
    "интерфейс": ["ui", "ux", "hud", "toolkit", "ugui", "onboarding"],
    "оптимизация": ["profiling", "performance", "fps", "memory", "gc", "lod"],
    "шейдер": ["shader", "urp", "rendergraph", "hlsl", "material"],
    "камера": ["camera", "cinemachine", "fov", "shake", "deoccluder"],
    "сохранение": ["save", "serialization", "atomic", "cloud", "schema"],
    "звук": ["audio", "sfx", "wav", "loudness", "lufs", "mixer"],
    "анимация": ["animation", "rig", "humanoid", "compression", "blend"],
    "риг": ["rig", "rigify", "humanoid", "bone", "armature"],
    "фолиаж": ["foliage", "leaf", "alpha", "card", "canopy"],
    "свет": ["lighting", "urp", "apv", "gi", "shadow", "bloom"],
    "туман": ["fog", "psx", "atmosphere", "lighting"],
    "текстура": ["texture", "pbr", "texel", "trim", "uv", "dither"],
    "навигация": ["navmesh", "navigation", "ai", "pathfinding", "agent"],
    "физика": ["physics", "rigidbody", "charactercontroller", "sweep", "collision"],
    "архитектура": ["architecture", "csharp", "asmdef", "sequencer", "oop"],
    "идея": ["idea", "validation", "hook", "prototype", "fresh"],
    "хук": ["hook", "validation", "outer", "capsule", "idea"],
    "цена": ["pricing", "business", "steam", "regional", "revenue"],
    "костер": ["xkoster", "vocabulary", "mental", "models", "indie"],
    "икскостер": ["xkoster", "vocabulary", "mental", "models", "indie"],
}


def stem(word: str) -> str:
    word = word.lower().replace("ё", "е")
    override = STEM_OVERRIDES.get(word)
    if override is not None:
        return override
    if word and all("\u0430" <= ch <= "\u044f" for ch in word):
        for suf in RU_SUFFIXES:
            if word.endswith(suf) and len(word) - len(suf) >= 4:
                return word[: -len(suf)]
        return word
    if "." in word or any(ch.isdigit() for ch in word):
        return word
    if word.endswith(("ss", "us", "is", "as", "ics")):
        return word
    if len(word) > 5 and word.endswith("ies"):
        return word[:-3] + "y"
    if len(word) >= 5 and word.endswith(("ches", "shes", "xes", "zes", "sses")):
        return word[:-2]
    if len(word) > 4 and word.endswith("es"):
        return word[:-1]
    for suf in ("ing", "ed"):
        if len(word) > len(suf) + 2 and word.endswith(suf):
            base = word[: -len(suf)]
            if len(base) >= 4 and base[-1] == base[-2] and base[-1] not in ("l", "s", "f", "z"):
                base = base[:-1]
            return base
    if len(word) > 4 and word.endswith("s"):
        return word[:-1]
    return word


def _build_synonyms_by_stem() -> dict[str, list[str]]:
    merged: dict[str, list[str]] = {}
    for key, values in SYNONYMS.items():
        st = stem(key)
        bucket = merged.setdefault(st, [])
        for val in values:
            if val not in bucket:
                bucket.append(val)
    return merged


SYNONYMS_BY_STEM = _build_synonyms_by_stem()


def _normalize_text(text: str) -> str:
    text = text.replace("Ё", "Е").replace("ё", "е")
    text = RE_CSHARP.sub(" csharp ", text)
    text = RE_CPP.sub(" cpp ", text)
    text = RE_DOTNET.sub(" dotnet ", text)
    return text


def tokenize(text: str) -> list[str]:
    out: list[str] = []
    norm = _normalize_text(text)
    for raw in TOKEN_RE.findall(norm):
        low = raw.lower()
        if low in STOPWORDS or (len(low) < 2 and low not in KEEP_SHORT_TOKENS):
            continue
        if "." in low:
            out.append(low)
            continue
        da_match = DIGIT_ALPHA_RE.match(low)
        if da_match:
            num_part, alpha_part = da_match.groups()
            out.append(low)
            if len(num_part) >= 2:
                out.append(num_part)
            if len(alpha_part) >= 2 and alpha_part not in STOPWORDS:
                out.append(stem(alpha_part))
            continue
        out.append(stem(low))
        parts = CAMEL_SPLIT_RE.findall(raw)
        if len(parts) > 1:
            for part in parts:
                pl = part.lower()
                if pl not in STOPWORDS and (len(pl) > 1 or pl in KEEP_SHORT_TOKENS):
                    out.append(stem(pl))
    return out


def _expand_query_weighted(query: str) -> list[tuple[str, float]]:
    base = tokenize(query)
    base_set = set(base)
    seen = set(base)
    weighted: list[tuple[str, float]] = [(tok, 1.0) for tok in base]
    suppress_rig = any(t in base_set for t in ("camera", "cinemachine", "камер", "камера"))
    # In a concrete production complaint, broad AI disclosure terms bury the task.
    specific_task = base_set.intersection({"катсцен", "cutscene", "упрощает", "упрощ", "прощ", "халтур"})
    visual_style = base_set.intersection({
        "желт", "желтит", "желтизн", "цвет", "палитр", "обводк", "заливк", "градиент",
        "фейд", "блик", "fade", "glint", "uistroke", "outline", "плашк", "оттенок", "заливает", "фоном",
    })
    if {"звук", "окружени"} <= base_set:
        for extra in ("soundscape", "ambience"):
            if extra not in seen:
                weighted.append((extra, 0.5))
                seen.add(extra)
    for tok in base:
        if tok == "интерфейс" and visual_style:
            # Broad toolkit/onboarding synonyms drown out the specific visual request.
            continue
        if tok == "звук" and base_set.intersection({"эмбиент", "окружени", "тишин", "soundscape"}):
            continue
        if tok == "ии" and (specific_task or visual_style):
            continue
        if tok == "rig" and suppress_rig:
            continue
        for alt in SYNONYMS_BY_STEM.get(tok, ()):
            st = stem(alt)
            if st not in seen:
                seen.add(st)
                weighted.append((st, 0.5))
    return weighted


def expand_query_tokens(query: str) -> list[str]:
    return [tok for tok, _ in _expand_query_weighted(query)]


def _parse_yaml_scalar(lines: list[str], key: str) -> str | None:
    pattern = re.compile(rf"^{key}:\s*(.*)$")
    for idx, line in enumerate(lines):
        m = pattern.match(line)
        if not m:
            continue
        raw_val = m.group(1).strip()
        if raw_val in {"", ">", ">-", ">+", "|", "|-", "|+"}:
            parts: list[str] = []
            for cont in lines[idx + 1 :]:
                if not cont.strip():
                    if parts:
                        continue
                    continue
                if cont[0] in (" ", "\t"):
                    parts.append(cont.strip())
                else:
                    break
            return " ".join(parts).strip().strip("'\"")
        return raw_val.strip("'\"")
    return None


def parse_frontmatter(text: str) -> tuple[dict[str, Any], str]:
    match = re.match(r"^---\n(.*?)\n---\n?", text, re.S)
    if not match:
        return {}, text
    meta: dict[str, Any] = {}
    fm_block = match.group(1)
    fm_lines = fm_block.splitlines()
    title_val = _parse_yaml_scalar(fm_lines, "(?:title|name)")
    if title_val:
        meta["title"] = title_val
    desc_val = _parse_yaml_scalar(fm_lines, "description")
    if desc_val:
        meta["description"] = desc_val
    tags_m = re.search(r"^tags:\s*\[(.*?)\]", fm_block, re.M)
    if tags_m:
        meta["tags"] = [t.strip().strip("'\"") for t in tags_m.group(1).split(",") if t.strip()]
    else:
        meta["tags"] = []
    status_val = _parse_yaml_scalar(fm_lines, "status")
    if status_val:
        meta["status"] = status_val
    return meta, text[match.end() :]


def extract_tldr(body: str) -> tuple[list[str], str]:
    match = re.search(re.escape(TLDR_START) + r"\n(.*?)\n" + re.escape(TLDR_END), body, re.S)
    if not match:
        return [], body
    lines = [ln.strip().lstrip("-").strip() for ln in match.group(1).splitlines() if ln.strip()]
    stripped = body[: match.start()] + body[match.end() :]
    return lines, stripped


def parse_symptoms(vault_root: Path) -> tuple[dict[str, list[str]], list[tuple[str, list[str]]]]:
    sym_path = vault_root / "SYMPTOMS.md"
    if not sym_path.is_file():
        return {}, []
    by_note: dict[str, list[str]] = defaultdict(list)
    entries: list[tuple[str, list[str]]] = []
    for line in sym_path.read_text(encoding="utf-8", errors="replace").splitlines():
        if not line.lstrip().startswith("- ") or "|" not in line:
            continue
        desc, target_part = line.lstrip()[2:].split("|", 1)
        desc = desc.strip()
        links = re.findall(r"\[\[([^\]|#]+)", target_part)
        if links:
            entries.append((desc, [lk.strip() for lk in links]))
            for lk in links:
                by_note[lk.strip().lower()].append(desc)
    return by_note, entries


def parse_doc(path: Path, source: str, root: Path, title_override: str | None = None,
              sym_map: dict[str, list[str]] | None = None) -> dict[str, Any]:
    text = path.read_text(encoding="utf-8", errors="replace")
    meta, body_raw = parse_frontmatter(text)
    tldr_lines, body_no_tldr = extract_tldr(body_raw)
    if not tldr_lines and meta.get("description"):
        tldr_lines = [meta["description"]]
    heads = re.findall(r"^#{1,4}\s+(.+)$", body_no_tldr, re.M)
    stem_name = path.stem
    title = title_override or meta.get("title") or stem_name
    tags = list(meta.get("tags") or [])
    if not tags and source.startswith("upstream:"):
        tags.append(source.split(":", 1)[1])
    sym_raw = (sym_map or {}).get(stem_name.lower(), []) + (sym_map or {}).get(title.lower(), [])
    sym_lines = list(dict.fromkeys(sym_raw))
    # Cap code blocks in body index to keep scoring focused on explanations.
    body_capped = re.sub(r"```.*?```", lambda m: m.group(0)[:500], body_no_tldr, flags=re.S)
    rel = str(path.relative_to(root)).replace(os.sep, "/")
    return {
        "title": title,
        "stem": stem_name,
        "source": source,
        "path": str(path),
        "rel": rel,
        "tags": tags,
        "status": meta.get("status", "ref"),
        "tldr": tldr_lines,
        "heads": heads,
        "sym": sym_lines,
        "fields": {
            "title": tokenize(title),
            "tags": tokenize(" ".join(tags)),
            "tldr": tokenize(" ".join(tldr_lines)),
            "heads": tokenize(" ".join(heads)),
            "body": tokenize(body_capped),
            "sym": tokenize(" ".join(sym_lines)),
        },
    }


def collect_upstream_docs(vault_root: Path) -> list[dict[str, Any]]:
    upstream_root = vault_root / "_upstream"
    if not upstream_root.is_dir():
        return []
    docs: list[dict[str, Any]] = []
    for repo_dir in sorted(p for p in upstream_root.iterdir() if p.is_dir() and not p.name.startswith(".")):
        source = f"upstream:{repo_dir.name}"
        seen_names: set[str] = set()
        # Prefer .claude/skills over duplicate .cursor/skills when both exist.
        has_claude_skills = (repo_dir / ".claude" / "skills").is_dir()
        filter_non_unity = repo_dir.name == "awesome-gamedev-agent-skills"
        for dirpath, dirnames, filenames in os.walk(repo_dir):
            cur = Path(dirpath)
            rel_parts = cur.relative_to(repo_dir).parts
            kept = []
            for d in sorted(dirnames):
                if d in {".git", "node_modules", "__pycache__", "site", "evals", "tests"}:
                    continue
                if has_claude_skills and len(rel_parts) == 0 and d == ".cursor":
                    continue
                if filter_non_unity and d in NON_UNITY_ENGINE_DIRS:
                    continue
                kept.append(d)
            dirnames[:] = kept
            if "SKILL.md" in filenames:
                skill_path = cur / "SKILL.md"
                skill_name = cur.name if cur != repo_dir else repo_dir.name
                if filter_non_unity and skill_name.lower().startswith(NON_UNITY_SKILL_PREFIXES):
                    continue
                key = skill_name.lower()
                if key in seen_names:
                    continue
                seen_names.add(key)
                docs.append(parse_doc(skill_path, source, repo_dir, title_override=skill_name))
    return docs


def _fold_nested_unity_headings(skill_dir: Path, doc: dict[str, Any]) -> None:
    refs_dir = skill_dir / "references"
    if not refs_dir.is_dir():
        return
    seen = {h.strip().lower() for h in doc["heads"]}
    extras: list[str] = []
    for ref_md in sorted(refs_dir.rglob("*.md")):
        if ref_md.name.upper() == "SECURITY.MD":
            continue
        stem_label = ref_md.stem.replace("-", " ").replace("_", " ").strip()
        if stem_label and stem_label.lower() not in seen:
            seen.add(stem_label.lower())
            extras.append(stem_label)
        text = ref_md.read_text(encoding="utf-8", errors="replace")
        for heading in re.findall(r"^##\s+(.+)$", text, re.M):
            cleaned = heading.strip()
            if cleaned and cleaned.lower() not in seen:
                seen.add(cleaned.lower())
                extras.append(cleaned)
    if extras:
        doc["heads"].extend(extras)
        doc["fields"]["heads"] = tokenize(" ".join(doc["heads"]))


def collect_unity_official_docs(unity_refs_root: Path | None) -> list[dict[str, Any]]:
    if not unity_refs_root or not unity_refs_root.is_dir():
        return []
    docs: list[dict[str, Any]] = []
    for child in sorted(p for p in unity_refs_root.iterdir() if p.is_dir() and not p.name.startswith(".")):
        candidates = (child / f"{child.name}.md", child / "SKILL.md")
        for target in candidates:
            if target.is_file():
                doc = parse_doc(target, "unity-official", unity_refs_root, title_override=child.name)
                _fold_nested_unity_headings(child, doc)
                docs.append(doc)
                break
    return docs


def collect_lihfolk_docs(lihfolk_root: Path | None) -> list[dict[str, Any]]:
    if not lihfolk_root or not lihfolk_root.is_dir():
        return []
    docs: list[dict[str, Any]] = []
    for folder in LIHFOLK_ALLOWED_DIRS:
        target = lihfolk_root / folder
        if not target.is_dir():
            continue
        for md_path in sorted(target.rglob("*.md")):
            docs.append(parse_doc(md_path, "lihfolk-local", lihfolk_root))
    # Fallback for test fixtures with custom folder names containing markdown notes.
    if not docs:
        for md_path in sorted(lihfolk_root.rglob("*.md")):
            if any(part.startswith((".", "_")) for part in md_path.relative_to(lihfolk_root).parts):
                continue
            docs.append(parse_doc(md_path, "lihfolk-local", lihfolk_root))
    return docs


def build_search_index(
    vault_root: Path = DEFAULT_VAULT_ROOT,
    unity_refs_root: Path | None = DEFAULT_UNITY_REFS,
    lihfolk_root: Path | None = DEFAULT_LIHFOLK_ROOT,
    include_lihfolk: bool = True,
) -> dict[str, Any]:
    sym_map, sym_entries = parse_symptoms(vault_root)
    docs: list[dict[str, Any]] = []

    if vault_root.is_dir():
        for dirpath, dirnames, filenames in os.walk(vault_root):
            cur = Path(dirpath)
            rel_cur = cur.relative_to(vault_root)
            dirnames[:] = sorted(
                d for d in dirnames
                if not d.startswith((".", "_")) and not (rel_cur == Path(".") and d in SKIP_NATIVE_DIRS)
            )
            for fname in sorted(filenames):
                if not fname.endswith(".md"):
                    continue
                if rel_cur == Path(".") and fname in SKIP_NATIVE_ROOT_FILES:
                    continue
                docs.append(parse_doc(cur / fname, "native", vault_root, sym_map=sym_map))

    docs.extend(collect_upstream_docs(vault_root))
    docs.extend(collect_unity_official_docs(unity_refs_root))
    if include_lihfolk:
        docs.extend(collect_lihfolk_docs(lihfolk_root))

    n_docs = len(docs) or 1
    avg_len: dict[str, float] = {}
    df: dict[str, dict[str, int]] = {f: defaultdict(int) for f in FIELD_WEIGHTS}
    for doc in docs:
        for field in FIELD_WEIGHTS:
            toks = doc["fields"][field]
            for tok in set(toks):
                df[field][tok] += 1
    for field in FIELD_WEIGHTS:
        avg_len[field] = sum(len(d["fields"][field]) for d in docs) / n_docs or 1.0

    idf: dict[str, dict[str, float]] = {}
    for field, counts in df.items():
        idf[field] = {
            tok: math.log(1.0 + (n_docs - freq + 0.5) / (freq + 0.5))
            for tok, freq in counts.items()
        }

    return {
        "docs": docs,
        "sym_entries": sym_entries,
        "avg_len": avg_len,
        "idf": idf,
    }


def _cache_path(vault_root: Path, unity_refs_root: Path | None,
                lihfolk_root: Path | None, include_lihfolk: bool) -> Path:
    cfg_key = hashlib.sha256(
        f"{vault_root}|{unity_refs_root}|{lihfolk_root}|{include_lihfolk}".encode()
    ).hexdigest()[:8]
    return vault_root / "_tools" / ".cache" / f"search_{cfg_key}.json"


def _iter_cache_files(vault_root: Path, unity_refs_root: Path | None,
                      lihfolk_root: Path | None, include_lihfolk: bool) -> list[Path]:
    files: list[Path] = []
    if vault_root.is_dir():
        for dirpath, dirnames, filenames in os.walk(vault_root):
            cur = Path(dirpath)
            rel_cur = cur.relative_to(vault_root)
            dirnames[:] = sorted(
                d for d in dirnames
                if not d.startswith((".", "_")) and not (rel_cur == Path(".") and d in SKIP_NATIVE_DIRS)
            )
            for fname in sorted(filenames):
                if fname.endswith(".md"):
                    files.append(cur / fname)
        upstream_root = vault_root / "_upstream"
        if upstream_root.is_dir():
            for dirpath, dirnames, filenames in os.walk(upstream_root):
                dirnames[:] = sorted(
                    d for d in dirnames
                    if d not in {".git", "node_modules", "__pycache__", "site", "evals", "tests"}
                )
                if "SKILL.md" in filenames:
                    files.append(Path(dirpath) / "SKILL.md")
    if unity_refs_root and unity_refs_root.is_dir():
        files.extend(sorted(unity_refs_root.rglob("*.md")))
    if include_lihfolk and lihfolk_root and lihfolk_root.is_dir():
        lf_files: list[Path] = []
        for folder in LIHFOLK_ALLOWED_DIRS:
            target = lihfolk_root / folder
            if target.is_dir():
                lf_files.extend(sorted(target.rglob("*.md")))
        if not lf_files:
            for md_path in sorted(lihfolk_root.rglob("*.md")):
                if any(part.startswith((".", "_")) for part in md_path.relative_to(lihfolk_root).parts):
                    continue
                lf_files.append(md_path)
        files.extend(lf_files)
    return files


def _cache_signature(vault_root: Path, unity_refs_root: Path | None,
                     lihfolk_root: Path | None, include_lihfolk: bool) -> str:
    h = hashlib.sha256()
    try:
        self_st = Path(__file__).stat()
        h.update(f"self:{self_st.st_mtime_ns}:{self_st.st_size}".encode())
    except OSError:
        pass
    h.update(f"{vault_root}|{unity_refs_root}|{lihfolk_root}|{include_lihfolk}".encode())
    for p in _iter_cache_files(vault_root, unity_refs_root, lihfolk_root, include_lihfolk):
        try:
            st = p.stat()
            h.update(f"{p}:{st.st_mtime_ns}:{st.st_size}".encode())
        except OSError:
            continue
    return h.hexdigest()


def load_or_build_index(
    vault_root: Path,
    unity_refs_root: Path | None,
    lihfolk_root: Path | None,
    include_lihfolk: bool,
    use_cache: bool = True,
) -> dict[str, Any]:
    cache_path = _cache_path(vault_root, unity_refs_root, lihfolk_root, include_lihfolk)
    if use_cache and vault_root == DEFAULT_VAULT_ROOT:
        sig = _cache_signature(vault_root, unity_refs_root, lihfolk_root, include_lihfolk)
        if cache_path.is_file():
            try:
                cached = json.loads(cache_path.read_text(encoding="utf-8"))
                if cached.get("sig") == sig:
                    return cached["index"]
            except (json.JSONDecodeError, OSError):
                pass
        idx = build_search_index(vault_root, unity_refs_root, lihfolk_root, include_lihfolk)
        tmp_path = cache_path.with_suffix(f".tmp.{os.getpid()}")
        try:
            cache_path.parent.mkdir(parents=True, exist_ok=True)
            tmp_path.write_text(json.dumps({"sig": sig, "index": idx}), encoding="utf-8")
            os.replace(tmp_path, cache_path)
        except OSError:
            try:
                if tmp_path.exists():
                    tmp_path.unlink()
            except OSError:
                pass
        return idx
    return build_search_index(vault_root, unity_refs_root, lihfolk_root, include_lihfolk)


def search(idx: dict[str, Any], query: str, k: int = 3, source_filter: str | None = None) -> list[dict[str, Any]]:
    q_tokens = _expand_query_weighted(query)
    if not q_tokens:
        return []
    avg_len = idx["avg_len"]
    idf = idx["idf"]
    scored: list[tuple[float, dict[str, Any]]] = []

    for doc in idx["docs"]:
        if source_filter and not doc["source"].startswith(source_filter):
            continue
        score = 0.0
        for field, weight in FIELD_WEIGHTS.items():
            toks = doc["fields"][field]
            if not toks:
                continue
            tf_map = Counter(toks)
            dl = len(toks)
            avgl = avg_len[field] or 1.0
            norm = K1 * (1.0 - B + B * (dl / avgl))
            field_score = 0.0
            f_idf = idf[field]
            for qt, q_weight in q_tokens:
                tf = tf_map.get(qt, 0)
                if tf:
                    field_score += q_weight * f_idf.get(qt, 0.0) * (tf * (K1 + 1.0)) / (tf + norm)
            score += field_score * weight
        if score <= 0.0:
            continue
        score *= SOURCE_BOOST.get(doc["source"], 1.0)
        scored.append((score, doc))

    scored.sort(key=lambda item: item[0], reverse=True)
    out: list[dict[str, Any]] = []
    for score, doc in scored[:k]:
        out.append({
            "title": doc["title"],
            "source": doc["source"],
            "path": doc["path"],
            "rel": doc["rel"],
            "score": round(score, 3),
            "tldr": doc["tldr"],
            "heads": doc["heads"][:8],
        })
    return out


def _find_doc(idx: dict[str, Any], title_query: str) -> dict[str, Any] | None:
    target = title_query.strip().lower()
    for doc in idx["docs"]:
        if doc["title"].lower() == target or doc.get("stem", "").lower() == target:
            return doc
    for doc in idx["docs"]:
        if target in doc["title"].lower() or target in doc.get("stem", "").lower():
            return doc
    return None


def list_sections(idx: dict[str, Any], title_query: str) -> list[str]:
    doc = _find_doc(idx, title_query)
    if not doc:
        return []
    text = Path(doc["path"]).read_text(encoding="utf-8", errors="replace")
    return re.findall(r"^##\s+(.+)$", text, re.M)


def read_section(idx: dict[str, Any], title_query: str, heading_query: str) -> str:
    doc = _find_doc(idx, title_query)
    if not doc:
        return f"Note not found: {title_query}"
    text = Path(doc["path"]).read_text(encoding="utf-8", errors="replace")
    matches = list(re.finditer(r"^##\s+(.+)$", text, re.M))
    hq = heading_query.strip().lower()
    for i, m in enumerate(matches):
        if hq in m.group(1).lower():
            start = m.start()
            end = matches[i + 1].start() if i + 1 < len(matches) else len(text)
            return text[start:end].strip()
    return f"Section '{heading_query}' not found in '{doc['title']}'. Available: {[m.group(1) for m in matches]}"


def matching_symptoms(idx: dict[str, Any], query: str, limit: int = 3) -> list[str]:
    q_set = set(expand_query_tokens(query))
    if not q_set:
        return []
    hits: list[tuple[int, str]] = []
    for desc, links in idx.get("sym_entries", []):
        overlap = len(q_set & set(tokenize(desc)))
        if overlap > 0:
            hits.append((overlap, f"{desc} -> {', '.join(links)}"))
    hits.sort(key=lambda item: item[0], reverse=True)
    return [line for _, line in hits[:limit]]


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Hybrid BM25F search router for UnityArtVault")
    parser.add_argument("query", nargs="*", help="Search query or note title")
    parser.add_argument("-k", type=int, default=3, help="Number of results")
    parser.add_argument("--source", default=None, help="Filter source prefix (native, upstream, unity-official, lihfolk-local)")
    parser.add_argument("--paths", action="store_true", help="Print titles, sources, and paths only")
    parser.add_argument("--json", action="store_true", dest="as_json", help="Emit JSON output")
    parser.add_argument("--sections", metavar="TITLE", help="List ## headings for a note")
    parser.add_argument("--read", nargs=2, metavar=("TITLE", "HEADING"), help="Print one ## section")
    parser.add_argument("--vault-root", type=Path, default=DEFAULT_VAULT_ROOT)
    parser.add_argument("--unity-refs", type=Path, default=DEFAULT_UNITY_REFS)
    parser.add_argument("--no-unity-refs", action="store_true")
    parser.add_argument("--lihfolk-root", type=Path, default=DEFAULT_LIHFOLK_ROOT)
    parser.add_argument("--no-lihfolk", action="store_true")
    parser.add_argument("--no-cache", action="store_true")
    args = parser.parse_args(argv)

    unity_refs = None if args.no_unity_refs else args.unity_refs
    include_lihfolk = not args.no_lihfolk
    idx = load_or_build_index(
        args.vault_root.resolve(),
        unity_refs.resolve() if unity_refs else None,
        args.lihfolk_root.resolve() if args.lihfolk_root else None,
        include_lihfolk=include_lihfolk,
        use_cache=not args.no_cache,
    )

    if args.sections:
        secs = list_sections(idx, args.sections)
        print("\n".join(secs) if secs else f"No sections found for: {args.sections}")
        return 0

    if args.read:
        print(read_section(idx, args.read[0], args.read[1]))
        return 0

    query = " ".join(args.query).strip()
    if not query:
        counts = Counter(d["source"] for d in idx["docs"])
        print("UnityArtVault index stats:")
        for src, cnt in sorted(counts.items()):
            print(f"  {src}: {cnt}")
        return 0

    results = search(idx, query, k=args.k, source_filter=args.source)
    syms = matching_symptoms(idx, query)

    if args.as_json:
        print(json.dumps({"query": query, "results": results, "symptoms": syms}, indent=2))
        return 0

    if args.paths:
        for r in results:
            print(f"[{r['source']}] {r['title']} :: {r['path']}")
        return 0

    if not results:
        print(f"No matching notes for: {query}")
        return 0

    for i, r in enumerate(results, 1):
        print(f"{i}. [{r['source']}] {r['title']} (score {r['score']})")
        print(f"   Path: {r['path']}")
        for bullet in r["tldr"][:4]:
            print(f"   - {bullet}")
        if i == 1 and r["heads"]:
            print(f"   Sections: {', '.join(r['heads'])}")
    if syms:
        print("Matching symptoms:")
        for s in syms:
            print(f"  * {s}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

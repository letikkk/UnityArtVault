---
title: Symptoms
tags: [hub, debugging, troubleshooting]
status: verified
---

# Symptoms

Map everyday visual, import, rigging, shader, audio, gameplay, design, UI, accessibility, profiling, playtesting, Steam, and AI-craft bugs straight to the note that fixes them.

## PSX and Retro Low-Poly
- Textures swim, stretch, or warp diagonally on long flat walls and roads | [[PSX Architecture and Tessellation Rules]]
- Road plane makes player feel dizzy when affine texture warping is enabled | [[Unity 6 URP Render Graph and Custom Shaders]]
- Thin fences or power lines sparkle and shimmer violently in the distance | [[PSX Low-Res Textures and Dithering]]
- Rainy night scene is flat black with zero readable silhouettes or depth | [[PSX Rainy Night Lighting and Fog]]
- Fog pops abruptly onto buildings or cuts off skybox awkwardly | [[PSX Rainy Night Lighting and Fog]]
- Night street lamps look washed out and daylight shadows remain baked into wall photos | [[PSX Low-Res Textures and Dithering]]
- Wet asphalt looks dry like chalk with no lamp reflection streaks | [[Worked Build - PSX Rainy Urban Block]]
- Low-res 3D render looks blurry instead of crisp chunky pixels | [[PSX Rainy Night Lighting and Fog]]

## PBR Materials, Textures, and Environments
- Materials turn bright pink or magenta after moving to URP | [[Unity 6 URP PBR Channel Packing and Mask Maps]]
- Normal map seams look inverted, inside-out, or lighting hits wrong side of bricks | [[Unity 6 URP PBR Channel Packing and Mask Maps]]
- Metallic surfaces look like matte plastic or glossy chrome looks overly white | [[Unity 6 URP PBR Channel Packing and Mask Maps]]
- Roughness or Mask Map produces wrong shininess values because of gamma | [[Unity 6 URP PBR Channel Packing and Mask Maps]]
- One wall looks razor sharp while the adjacent wall looks blurry and muddy | [[Texel Density Trim Sheets and Modular Kits]]
- Lightmap bake shows dark black blotches, light leaks, or UV bleeding seams | [[LODs Lightmaps and Reflection Probes in URP]]
- Modular wall pieces leave hairline gaps or Z-fight at corners | [[Texel Density Trim Sheets and Modular Kits]]
- Distant props pop harshly into view when swapping LOD meshes | [[LODs Lightmaps and Reflection Probes in URP]]
- High-poly bevels show wavy bake artifacts, skewing, or X-shading normal seams | [[High-to-Low Cage Baking and MikkTSpace Sync]]
- Multi-tile UDIM textures fail to display properly in Unity 6 URP Lit | [[UV Unwrapping SLIM Packing and UDIMs vs Atlases]]

## Blender to Unity Export and Foliage
- Model reads as stacked primitives, wrong profile silhouette, floating or intersecting parts, missing clearance / геометрия, фаски, зазоры, силуэт | [[Measured Blender Modeling from Profiles to Play Camera]]
- Exported mesh imports rotated 90 degrees sideways or lying on its back | [[Blender Scene Setup Scale Axis and Pivots]]
- Exported mesh imports 100x too big or scale reads 100 in Unity Inspector | [[Blender Scene Setup Scale Axis and Pivots]]
- Door or chest rotates around the world center instead of its hinge | [[Blender Scene Setup Scale Axis and Pivots]]
- Hard edges look smooth-shaded like mush or Auto Smooth missing in Blender 4.2/5.x | [[Hard-Surface Modeling Weighted Normals and Smooth by Angle]]
- Geometry Nodes asset loses UVs, color attributes, or instances after export | [[Geometry Nodes for Game Assets and Destructive Baking]]
- Exported UCX_ or COL_ collision mesh does not become a Unity collider automatically | [[Worked Build - Semi-Realistic Urban Prop and Facade]]
- GLB ORM texture looks wrong or FBX shapekey normals break across Blender versions | [[FBX vs GLB Export Settings for Unity 6]]
- Trees and shrubs look like stiff flat plastic cards with harsh white fringes | [[Modular Foliage and Alpha Cards]]

## Characters, Rigging, and Animation
- Character elbows, knees, or shoulders collapse flat or pinch when bending | [[Character Budgets Topology and Silhouette]]
- Humanoid Avatar turns red or arms twist weirdly in Unity Muscle Setup | [[Blender Rigify and Mixamo to Unity Humanoid]]
- Extra vertices drag behind the character or stretch to infinity during walk | [[Blender Rigify and Mixamo to Unity Humanoid]]
- Character floats above ground or slides feet during locomotion cycle | [[Animation Clip Compression Retargeting and State Machines]]
- Looping animation stutters or snaps on the final frame | [[Animation Clip Compression Retargeting and State Machines]]
- Control rig helper bones or disconnected Rigify DEF bones break Unity skinning | [[Blender Rigify and Mixamo to Unity Humanoid]]
- Multiple animations or shape key curves fail to export cleanly from Blender 5.x | [[Animation Clip Compression Retargeting and State Machines]]

## Shaders, Lighting, VFX, and Audio
- Custom URP Renderer Feature breaks after upgrading to Unity 6.4+ or 6.7 LTS | [[Unity 6 URP Render Graph and Custom Shaders]]
- SRP Batcher stops batching custom shader materials or GPU Resident Drawer fails | [[Unity 6 URP Render Graph and Custom Shaders]]
- Enlighten Realtime GI, Dynamic Batching, or Baked Occlusion warnings appear in 6.7 | [[Unity 6 URP Lighting APV Surface Cache GI Forward Plus and Shadows]]
- APV probes leak outdoor light indoors or shadow cascades shimmer at distance | [[Unity 6 URP Lighting APV Surface Cache GI Forward Plus and Shadows]]
- Bloom turns every white shirt and lamp post into an unreadable glowing blob | [[URP Atmospheric Lighting Post-Processing and Readability]]
- Rain particles vanish when walking quickly or legacy Scene View Overdraw is missing | [[VFX Particle Budgets and Diegetic Effects]]
- Footsteps and ambient loops hitch on load or consume hundreds of MB of RAM | [[Real Recorded Audio Pipeline and Licensing]]
- Procedural AudioClip.Create beep sounds cheap or BBC/Freesound clip blocks release | [[Real Recorded Audio Pipeline and Licensing]]
- Game audio sounds too loud or clipped against console and PC loudness targets | [[Real Recorded Audio Pipeline and Licensing]]
- Dark horror corridor has zero navigation affordance and player gets stuck | [[URP Atmospheric Lighting Post-Processing and Readability]]
- Asset looks fine in Blender viewport but fails in actual gameplay camera | [[Asset Quality Rubric and Blind Critique]]

## Gameplay, Physics, Input, Cameras, AI, and Saves
- Static flags or singletons keep stale data between Play runs in Unity 6.6+/6.7 | [[Unity 6 CSharp Architecture Assembly Definitions ScriptableObjects DI and Awaitable]]
- Full project recompiles slowly or circular references block unit test assemblies | [[Unity 6 CSharp Architecture Assembly Definitions ScriptableObjects DI and Awaitable]]
- Async Awaitable keeps running after GameObject destruction or throws missing ref | [[Unity 6 CSharp Architecture Assembly Definitions ScriptableObjects DI and Awaitable]]
- Rebind operation leaks memory or device prompts show wrong controller glyphs | [[Unity 6 Input System Action Maps Rebinding Prompts and Buffering]]
- Moving Rigidbody jitters between frames or raycasts allocate GC garbage every tick | [[Unity 6 3D Gameplay Physics CharacterController Rigidbody Interpolation and Sweeps]]
- Old CinemachineVirtualCamera scripts fail to compile in Unity 6 Cinemachine 3.x | [[Cinemachine 3 Camera Architecture and 2x Migration]]
- NavMeshAgent stalls on gaps or AI behavior/blend trees sprawl into unmaintainable code | [[AI Navigation 2 and Decision Architecture NavMesh HFSM Behavior Utility AI and GOAP]]
- Crash during save write corrupts player progress or old save version crashes on load | [[Production Save Systems Versioned Schemas Atomic Writes and Cloud Sync]]

## Game Design, Feel, Level Design, and Pacing
- Core loop feels repetitive or progression rewards lack meaningful risk-reward | [[Core Loops Systems and Risk-Reward Tuning]]
- Co-op progression feels flat after upgrades; team plays identically / френдслоп, фарм, фармилки, кооператив, прогрессия, R.E.P.O., REPO, How to Fish, Content Warning | [[Core Loops Systems and Risk-Reward Tuning]]
- Playable plot twist falls flat or relies on exposition instead of player curiosity / сюжетный поворот, линейный сюжет, твист через действие, Pirate Software, Heartbound, Scawy Game, Fears to Fathom | [[Narrative Through Gameplay]]
- Attacks feel weightless with weak hit confirmation or sickening camera shake | [[Game Feel Juice Camera Shake and Audio-Visual Feedback]]
- Jumping feels floaty, sluggish, or misses ledge presses by one or two frames | [[Combat and Movement Tuning Frame Data and Jump Curves]]
- Enemy attacks feel unfair or unreadable during fast combat exchanges | [[Combat and Movement Tuning Frame Data and Jump Curves]]
- Players get lost in greyboxed spaces or doorways feel cramped for the camera | [[Level Design Metrics ProBuilder Greyboxing and Spatial Flow]]
- Combat encounters feel flat without tension peaks, flanking choices, or breathers | [[Encounter Pacing Enemy Roles and Arena Geometry]]
- Players rely on quest markers, ignore lore, or get lost without hand-holding in non-linear worlds / ведение по сюжету, маркеры квестов, без подсказок, нелинейное исследование, rumor log | [[Story Guidance, Player Pull and Non-Linear Discovery]]
- Game feels padded, repetitive, or reliant on flat HP-sponge scaling instead of meaningful escalation / растяжение контента, филлер, реиграбельность, эскалация, rule layering | [[Sustainable Content Stretching and Escalation Design]]
- Long flat stretches feel boring, tension never releases, or co-op lobbies feel dead between runs / скука, анти-скука, мёртвые паузы, контраст тона, хаб, кооп хаос, decompression | [[Boredom Breakers, Tonal Contrast and Social Pacing]]

## UI Toolkit, UX, and Accessibility
- UI Toolkit theme overrides break styles in 6.7 or UIDocument vs Panel Renderer unclear | [[Unity 6 UI Toolkit Runtime Architecture Panel Renderer and Data Binding]]
- Gamepad or keyboard loses focus inside menus or long lists stutter at runtime | [[UI Toolkit vs uGUI Decision Matrix and Gamepad Focus Navigation]]
- Low-contrast UI text, color-only cues, or missing captions exclude players | [[Game Accessibility WCAG XAG and Unity Accessibility Module]]
- First-time players skip tutorial text walls and immediately fail core mechanics | [[Player Onboarding FTUE Diegetic Feedback and HUD Clarity]]

## Profiling, Memory, and Build QA
- Frame rate spikes with unclear CPU vs GPU bottleneck or frame-budget overrun | [[Unity 6 CPU GPU Profiling Frame Debugger and RenderDoc Triage]]
- GC spikes every few seconds or Addressables memory never drops after scene unload | [[Unity 6 Memory Management GC Elimination and Addressables Budgets]]
- Regressions slip into builds due to missing CI tests, screenshot diffs, or huge size | [[Unity 6 Automated Testing Performance CI Screenshot Regression and Build QA]]
- Automated asset audit misses Read/Write flags, sRGB masks, or shader errors | [[Automated Unity Asset Verification Checklist]]

## Indie Production, Playtesting, Steam, and AI Craft
- Idea feels like a generic clone or has zero clear 3-second hook | [[Idea Validation Hooks and Rapid Prototyping]]
- Concept mixes too many genres or fails the 15-second playable fantasy test | [[Idea Validation Hooks and Rapid Prototyping]]
- Multi-month indie project stalled in "I need to think" paralysis or scope creep | [[Indie Production Discipline Warmup and Finishing Games]]
- Polish is eating 80% of dev time or project keeps dying before real game design | [[Indie Production Discipline Warmup and Finishing Games]]
- First-time players die in 3-5 seconds, hit soft-locks, or miss core mechanics | [[Playtesting Critique and 18-Games Failure Taxonomy]]
- Demo median playtime is under 20-30 minutes or players churn in first 10 minutes | [[Playtesting Critique and 18-Games Failure Taxonomy]]
- Steam store page has low wishlist conversion, weak capsule CTR, or silent launch | [[Steam Store Page Capsules Next Fest and Indie Marketing]]
- Steam Next Fest returns collapsed or itch.io page stopped indexing on VPN | [[Steam Store Page Capsules Next Fest and Indie Marketing]]
- Publisher rejected pitch deck, asked 30% for $0 funding, or deal math looks predatory | [[Indie Business Publishers Self-Publishing and Pricing]]
- Paid wishlist ads lose money after Steam 30% cut, taxes, and regional pricing | [[Indie Business Publishers Self-Publishing and Pricing]]
- Players accuse art, capsule, UI, or dialogue of being AI slop or review-bomb AI tag | [[AI Pragmatism Craft and Avoiding AI Slop in Game Dev]]
- Need bilingual RU/EN game-design term definitions or Xkoster mental-model lookup | [[Xkoster Game Design Vocabulary and Mental Models]]

## Player control, visual development and execution quality
- Cutscene or automation steals meaningful player agency during interactive actions / лифт сам везёт на этаж, катсцена отбирает управление, кнопки лифта, elevator steals player agency | [[Player Agency, Embodiment and Environmental Interactivity]]
- Minigames or short interactive tasks feel shallow, repetitive, or overly automated / скучные мини-игры, мини-миссии, всё по кнопке E, интерактивные механики | [[Interaction Depth and Systemic Object Design]]
- First-person hand or prop interaction misses contact timing or feels disconnected / анимация взаимодействия от первого лица, рука мимо предмета, момент контакта | [[Secondary Motion and Reactive Objects]]
- Interactive buttons or switches stay inert, repeat-fire, or lose systemic state / декоративная кнопка не реагирует, сломан переключатель, повторное нажатие | [[Interaction Depth and Systemic Object Design]]
- Excessive cutscenes, dead waiting time, or broken control handoff after skip / слишком много катсцен, затянутое ожидание, потеря управления после пропуска, cutscene spam pacing | [[Gameplay Pacing, Dead Time and Cinematic Transitions]]
- Boring repetitive traversal across empty routes needing compression or montage / долгая нудная поездка на самокате до 14 школы, скучно ехать по пустой дороге, scooter ride travel skip | [[Meaningful Traversal and Travel Compression]]
- Diegetic computer plays a passive cutscene instead of a usable OS/app / компьютер показывает катсцену вместо рабочей ОС, открыть программу, скачать файл, diegetic computer desktop | [[Diegetic Computers, Operating Systems and Interactive Devices]]
- Missing visual reference study or moodboard before art/modeling begins / не изучены визуальные референсы, подбор изображений, мудборд, gather visual references | [[Visual Research and Reference Gathering]]
- Need asset sheets, model turnarounds, or reference views for Blender modeling / ассет шит, лист ассетов, ракурсы, концепт-арт, asset sheet model sheet turnaround | [[Concept Art, Asset Sheets and Reference-Driven Modeling]]
- Sourcing or reusing 3D models, textures, rigs, animations, and licenses (Poly Haven, Kenney, itch.io) / скачать бесплатные 3D модели с текстурами и ригом, лицензия ассетов itch.io, rigged characters | [[From Blockout to Production-Ready Assets]]
- Placeholder primitives or rough low-poly blocks left in scene past blockout / вместо моделей кубы и блоки, остались заглушки, replace placeholder primitives | [[From Blockout to Production-Ready Assets]]
- Need side-by-side Play Mode vs reference screenshot comparison before/after fixes / сравнить скриншот Play Mode с референсом, визуальные расхождения, reference comparison recapture | [[Visual Fidelity and Reference Comparison]]
- UI art direction mismatches reference game style, typography, or layout proportions / стиль интерфейса по фото, Voices of the Void, VotV, шаблонные карточки, UI style mismatch | [[UI Art Direction, Reference Analysis and Visual Fidelity]]
- AI agent shortcuts, premature simplification, or unfinished creative work / ИИ всё упрощает, экономия токенов, халтура, недоделки, agent shortcuts scope cutting | [[AI Agent Execution Discipline and Creative Quality Standards]]

## Immersion, UI and project continuity
- Locations and menus lack shared visual cohesion or an aesthetic board / нет общего стиля, доска эстетики, aesthetic board art bible | [[Visual Identity and Aesthetic Boards]]
- Unintended yellow, amber, or cream cast across UI screens and neutral whites / жёлтый интерфейс, желтизна, белый стал кремовым, yellow tint amber bias color cast | [[Color Psychology and Palette Design]]
- Over-decorated template UI with heavy borders, fills, gradients, or static screens / шаблонный ИИ интерфейс, фон на каждом элементе, всё залито фоном, UIStroke, градиенты, нет fade и бликов, static menu | [[UI Game Feel and Interaction Feedback]]
- Blender 36-scene staging benchmarks (optional A/B reference: cellar, barn, workshop) / бенчмарки Blender 36 сцен, подвал амбар мастерская, cellar barn workshop A/B first frame | [[Blender Scene Benchmarks and Visual Decisions]]
- PSX outdoor path or gate vanishes into dark foreground shadows / PSX пропала дорожка и калитка в тенях, тёмный передний план | [[Blender Scene Benchmarks and Visual Decisions]]
- VHS interior window overpowers focal CRT or shelves look repetitively stuffed / VHS мастерская окно ярче CRT, полки забиты коробками | [[Blender Scene Benchmarks and Visual Decisions]]
- Voxel handrail appears floating from hidden brackets or distant ridge shows checkerboard / воксельный поручень висит, крепёж, ромбы на дальнем склоне | [[Blender Scene Benchmarks and Visual Decisions]]
- Frame lacks focal hierarchy or fails to communicate environmental story / в кадре не видно главного, локация не рассказывает историю, composition focal hierarchy | [[Visual Storytelling and Composition QA]]
- NPC feels lifeless with vacant stare or missing proximity/breathing response / неживой NPC смотрит в пустоту, нет реакции на игрока, gaze eye contact idle breathing | [[Character Presence and Microanimations]]
- Props move rigidly without inertia, lag, or liquid/secondary follow-through / предметы как приклеенные, жидкость не колышется, secondary motion inertia | [[Secondary Motion and Reactive Objects]]
- Empty soundscape or missing grounded spatial room tone for the location / звуки окружения, пустая звуковая среда, не слышно локацию, environmental audio soundscape | [[Environmental Audio and Soundscapes]]
- Nonstop background music flattens tension where silence contrast fits better / постоянная музыка убивает атмосферу, нужна тишина, silence emotional sound design | [[Silence and Emotional Sound Design]]
- Story lives solely in text logs detached from playable verbs / сюжет только в записках, история не связана с действиями, narrative through gameplay | [[Narrative Through Gameplay]]
- Horror fails to build dread without cheap jumpscares or scripted chases / хоррор не пугает без скримеров, нет напряжения, psychological horror suspense | [[Psychological Horror and Tension Design]]
- World lacks rewarding curiosity loops, readable clues, or optional secrets / нечего исследовать, нет секретов и загадок, secrets curiosity hidden content | [[Curiosity, Secrets and Discovery]]
- Choices feel cosmetic with identical outcomes regardless of player action / ложный выбор, разные кнопки с одним исходом, meaningful choices consequences | [[Meaningful Choices and Consequences]]
- Sterile world lacking causally consistent physical traces and sensory storytelling / мир стерильный, история окружения не чувствуется, sensory storytelling immersion | [[Sensory Storytelling and Immersion]]
- Players stall on puzzles or intrusive hints spoil self-directed discovery / игрок застрял в пазле, подсказка мешает исследованию, adaptive hint invisible tutorial | [[Invisible Tutorials and Adaptive Hints]]
- New chat lost project decisions, status, or next reproducible verification step / новый чат забыл решения и прогресс, передать контекст, память проекта, project memory handoff | [[Persistent Project Memory]]
- Starting a new game needing proportional kickoff questions or optional GDD template / новый проект, анкета GDD, интервью с автором, вопросы перед началом игры, kickoff questionnaire | [[Living Game Design Documents]]
- Visual direction mixing clashing asset kits; optional style-library boundaries / библиотека стилей, не смешивать ассеты, Scawy Game, Gamble With Your Friends, Fears to Fathom, style library | [[Visual Identity and Aesthetic Boards]]
- Maintaining a lightweight living GDD and decision rationale log / живой диздок, журнал решений, living GDD design decisions | [[Living Game Design Documents]]
- Need a state/event/parameter matrix for interconnected mechanics / матрица механик, событий и параметров, systemic content mechanics matrix | [[Systemic Content and Mechanics Matrices]]

## 2D, Multiplayer, Localization and Steamworks SDK
- Blurry or jittering pixel art, URP PixelPerfectCamera conflict, SpriteAtlas V2, or 2D physics mismatch / размытый пиксель-арт, tilemap, ruletile, physics2d | [[Unity 6 2D Pipeline Sprites Tilemaps and Physics]]
- Multiplayer desync, port 7979 startup conflict, NGO vs Netcode ghosts, prediction/lag / рассинхрон мультиплеера, конфликт порта 7979, authority rollback mppm | [[Unity 6 Multiplayer Netcode Authority and Replication]]
- Localization text overflow, missing translations, Cyrillic/CJK glyphs, or RTL layout / текст вылезает в локализации, No translation found, шрифты CJK, RTL | [[Unity 6 Localization TextMeshPro Fonts and RTL Pipelines]]
- SteamPipe depot/vdf setup, Auto-Cloud vs ISteamRemoteStorage, offline achievements, or Deck Verified / настроить SteamPipe депоты, vdf, ачивки, Steam Deck | [[Steamworks SDK Integration Builds Depots and Cloud Saves]]
- Clashing Blender asset packs, floating/clipping props, crude stairs/pipes/doors, or jarring unmotivated signage / мешанина стилей в Blender, чужие паки с itch.io, неон казино LUCKY CLUB, левитируют предметы, пересечения, лестница трубы дверь, белые блоки коллайдеров | [[Blender Scene Assembly Style Harmonization and Spatial QA]]
- Balusters missing handrail contact, protruding stair treads, flat wall-overlaid door, or clipping barrel hoops / балясины не достают до перил, зазор, проступи полосят тетиву, плоская дверь как из Roblox, обручи клиппят в бочку | [[Blender Scene Assembly Style Harmonization and Spatial QA]]
- Washed contact shadows, unlit overhead lamp, glTF Euler mismatch, opaque spotlight glass, voxel z-fighting, or flat CRT / вымытые тени, лампа не светит, glTF поворот, стекло прожектора, чёрные кубы z-fighting, плоский экран CRT | [[Blender Scene Assembly Style Harmonization and Spatial QA]]
- Cozy LowPoly shading clash mixing glossy spheres, faceted props, and photoreal stone / Cozy LowPoly непрогруженные текстуры, глянцевые пузырьки, гранёные тыквы, фотореалистичный камень | [[Blender Scene Assembly Style Harmonization and Spatial QA]]
- Over-lit or overly glossy toon props needing matte stylized shading without outlines / пластиковые глянцевые стулья, пересвеченный стол, Toon, матово как в How to Fish, Lucky Bait Casino, без обводок | [[Blender Scene Assembly Style Harmonization and Spatial QA]]
- Mixed texel/voxel density, coplanar black fence post, magenta PSX FBX textures, floating caps, or unseparated glTF tree sheet / воксельная бочка, гладкие коробки, чёрный столб, пурпурные текстуры PSX FBX, улетевшие колпачки, лист деревьев | [[Blender Scene Assembly Style Harmonization and Spatial QA]]
- Sparse outdoor foliage, empty horizon behind hills, weeds clipping fences, vanished instanced trees, or voxel ridge holes / мало травы и деревьев, пустой горизонт, сорняки пробивают калитку, исчезли деревья, чёрные дыры в воксельных горах | [[Blender Scene Assembly Style Harmonization and Spatial QA]]
- Character falls through floor, tunnels, or jitters while walking / персонаж проваливается под пол или дергается при ходьбе | [[Unity 6 3D Gameplay Physics CharacterController Rigidbody Interpolation and Sweeps]]
- Blurry textures or plastic-looking glossy materials / картинка мыльная, текстуры размытые, материалы блестят как пластик | [[Unity 6 URP PBR Channel Packing and Mask Maps]]
- Frame stalls, freezes, or FPS drops from GC spikes / игра тормозит, фризит, проседает FPS, GC спайки | [[Unity 6 Memory Management GC Elimination and Addressables Budgets]]
- Burnout, scope creep, or trouble finishing an indie game / выгорание, не могу доделать инди игру, разросся скоуп | [[Indie Production Discipline Warmup and Finishing Games]]
- Empty room center, uniform confetti scatter, cloned crates, or raw XYZ floating props / пустой центр комнаты, равномерно раскиданный хлам, однотипные ящики, плавающие пропсы | [[Environment Set Dressing Cluttering and Relational Scene Layout]]
- Flat 1:1 lighting, competing lamps, pitch-black doorway cutout, or blown-out AgX albedo / плоский свет 1:1, конкурирующие лампы, чёрный прямоугольник дверного проёма, пересвеченный AgX альбедо | [[URP Atmospheric Lighting Post-Processing and Readability]]
- Overstuffed shelves ignoring work-zone logic and clear door-swing paths / полки забиты коробками без логики рабочей зоны и свободных проходов | [[Environment Set Dressing Cluttering and Relational Scene Layout]]

## Specialist Execution
- Scene changes disappear after reopen, prefab source accidentally changed, Undo affects other editor actions / префаб, авторинг, сохранение сцены | [[Unity Editor Scene and Prefab Authoring with Preview Undo and Persistence]]
- Main subject disappears behind nearby geometry or blends into background / окклюзия, матт, силуэт | [[Visual Fidelity and Reference Comparison]]
- Repeat a proven fix in a later chat; previous evidence might be stale / проверенный рецепт проекта | [[Persistent Project Memory]]

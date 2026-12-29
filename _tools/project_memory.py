"""Inspect a Unity project's optional documents. Create only explicitly named missing pages."""
import argparse
from pathlib import Path
import sys

TEMPLATES = {
    "GameVision": ("Замысел игры", ""),
    "ArtBible": ("Художественное направление", "Эталонные кадры и источники|Формы, свет и палитра|Персонажи и материалы|UI, движение, фокус и снижение эффектов|Осознанные исключения"),
    "Narrative": ("История", "События мира|Действие и открытие|Кто что знает|Ветки и пропущенные улики"),
    "GameSystems": ("Игровые системы", "Правила и параметры|Событие, условие, переход, реакция|Отмена, повтор и загрузка|Проверки"),
    "AssetRegistry": ("Реестр ассетов", "ID, исходник, путь в проекте|Автор и лицензия|Стадия и замена заглушек|Проверка с игровой камеры"),
    "DesignDecisions": ("Журнал решений", "Дата, ID, статус|Решение и причина|Альтернативы и последствия|Условие пересмотра"),
    "DevelopmentStatus": ("Состояние разработки", "Дата и цель|Что изменилось и где|Как проверено и что осталось|Следующий воспроизводимый шаг"),
    "KnownIssues": ("Открытые проблемы", "Сцена, версия и условия|Шаги воспроизведения|Ожидание и результат|Следующая проверка"),
}


def records(project, create=()):
    root = Path(project).resolve(strict=True)
    if not (root / "Assets").is_dir() or not (root / "ProjectSettings/ProjectVersion.txt").is_file():
        raise ValueError("Expected Unity root with Assets and ProjectSettings/ProjectVersion.txt")
    wanted = set(create)
    if wanted.difference(TEMPLATES):
        raise ValueError("Unknown template")
    folder = root / "GameDocumentation"
    if folder.is_symlink() or (folder.exists() and not folder.is_dir()):
        raise ValueError("Expected an ordinary GameDocumentation directory")
    if wanted:
        folder.mkdir(exist_ok=True)
    result = {}
    for key, (title, headings) in TEMPLATES.items():
        path = folder / (key + ".md")
        if path.is_symlink() or (path.exists() and not path.is_file()):
            status = "skipped"
        elif path.exists():
            status = "existing"
        elif key in wanted:
            content = "# " + title + "\n\n" + "\n\n".join("## " + h for h in headings.split("|")) + "\n"
            if key == "GameVision":
                content = (Path(__file__).parent / "templates" / "GDD.ru.md").read_text(encoding="utf-8")
            with path.open("x", encoding="utf-8") as out:
                out.write(content)
            status = "created"
        else:
            status = "missing"
        result[key] = status
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project", type=Path)
    parser.add_argument("--create", nargs="+", choices=tuple(TEMPLATES), default=[])
    args = parser.parse_args()
    try:
        statuses = records(args.project, args.create)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    for key, status in statuses.items():
        print(f"{status:10} GameDocumentation/{key}.md")
    return int(any(statuses[k] == "skipped" for k in args.create))


if __name__ == "__main__":
    sys.exit(main())

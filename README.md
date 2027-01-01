# Скилы для AI-видео на русском — ChatGPT / Codex

**Адаптация репозитория [FuadPsy/ai-video-skills-ru](https://github.com/FuadPsy/ai-video-skills-ru) для OpenAI Agent Skills.** Исходная версия Claude остаётся отдельной. Сохранены 12 авторских скилов, четыре Python-инструмента, шаблон 3D-сцены и Remotion-компонент. Добавлен 13-й, необязательный координатор полного видеопроцесса.

In English: 12 Russian-language video production skills adapted for ChatGPT and Codex, plus an optional pipeline coordinator. The core workflows and original helper scripts are retained.

## Что внутри

| Скил | Назначение |
|---|---|
| [ai-video-pipeline](skills/ai-video-pipeline/SKILL.md) | Координатор: от идеи и сценария до приёмки и упаковки |
| [motion-director](skills/motion-director/SKILL.md) | Мир ролика, образ, визуальный хук, антишаблоны |
| [realistic-ai-video](skills/realistic-ai-video/SKILL.md) | Раскадровка, промпты, стабильность героя и предметов |
| [previz-kamery](skills/previz-kamery/SKILL.md) | 3D-превиз точного движения камеры |
| [igra-litsa](skills/igra-litsa/SKILL.md) | Актёрская партитура аватаров |
| [rezhissura-golosa](skills/rezhissura-golosa/SKILL.md) | Озвучка, замеры дублей, паузы |
| [priemka-dublya](skills/priemka-dublya/SKILL.md) | Контроль артефактов клипов и стыков |
| [odin-svet](skills/odin-svet/SKILL.md) | Сведение цвета к эталону |
| [animation-on-twos](skills/animation-on-twos/SKILL.md) | Каденция рисованной анимации |
| [talking-head-rakursy](skills/talking-head-rakursy/SKILL.md) | 14 ракурсов говорящей головы, монтажный ритм |
| [razbor-video](skills/razbor-video/SKILL.md) | Разбор видео реальными кадрами, таймкодами и звуком |
| [stili-opuscar](skills/stili-opuscar/SKILL.md) | Оригинальные направления по приёмам Lemo-Opuscar |
| [psychology-before-sleep](skills/psychology-before-sleep/SKILL.md) | Спокойные длинные лекции и научный фактчек |

## Как начать

### 1. ChatGPT

В настольном приложении ChatGPT откройте раздел **Skills**. Попросите в чате создать/установить скилы **из этой адаптированной папки** (у каждого — свой `SKILL.md` и ресурсы). Если данной версии приложения доступен импорт навыков, импортируйте нужные папки целиком, а не один текстовый файл: иначе не попадут Python-скрипты и шаблоны. Раздел и способ установки зависят от поверхности и доступных возможностей аккаунта.

После установки можно начать с «Используй ai-video-pipeline для подготовки нового ролика» или запросить отдельный скил по имени. Короткие задачи не требуют всех скилов, широкий запрос использует координатор. Скил — это инструкция к рабочему процессу, а не пароль, лицензия, подписка или доступ к сторонним серверам.

### 2. Codex в конкретном проекте (Windows/Linux/macOS)

Распакуйте репозиторий. Из корня посмотрите, что будет размещено в проекте:

```powershell
py -3 tools/install_codex_skills.py --project "C:\Projects\video-project"
```

Если список верен, добавьте `--apply`:

```powershell
py -3 tools/install_codex_skills.py --project "C:\Projects\video-project" --apply
```

Linux/macOS: используйте `python3` вместо `py -3` и путь вашего проекта. Скрипт без аргумента `--apply` ничего не записывает; он копирует все навыки в `.agents/skills/` выбранного проекта. Существующий скил не перезаписывает без явного `--replace`. Можно выбрать один или несколько через `--skill motion-director --skill priemka-dublya`.

Для личного использования в Codex на этой машине используйте `--user` вместо `--project` — файлы будут помещены в `~/.agents/skills/`. Начните новую сессию проекта, чтобы навыки обнаружились. Вызов по имени: `$ai-video-pipeline`, `$realistic-ai-video` и т. д.

Без установки можно открыть **этот репозиторий** как проект Codex: корневой `AGENTS.md` объясняет, какой `skills/<имя>/SKILL.md` читать. Этот файл не переписывает системные настройки ChatGPT.

Официальная документация:
- [Build skills — ChatGPT Learn](https://learn.chatgpt.com/docs/build-skills)
- [Customization — ChatGPT Learn](https://learn.chatgpt.com/docs/customization/overview)

### 3. Зависимости для собственных вычислений

Текстовые скилы работают без Python, ffmpeg и сторонних приложений. Для вспомогательных скриптов нужны:
- Python 3.10+;
- ffmpeg и ffprobe в PATH;
- для `priemka.py` и `odin_svet.py` — numpy и Pillow;
- для `kamera.py sverka` — numpy и OpenCV.

При необходимости установите зависимости в отдельную виртуальную среду командой `python -m pip install -r requirements-media.txt`. Сами скилы не должны автоматически ставить сторонние пакеты. Remotion-превиз требует отдельного настроенного проекта с React, Remotion и three. Remotion Lambda требует отдельного облачного подключения, ни ключей, ни платёжных данных в репозитории нет.

### Примеры запросов

- «Используй motion-director. Придумай три оригинальных визуальных мира психологического ролика о расставании».
- «Разбери приложенный клип по кадрам. Камера должна отъезжать, а не наезжать».
- «Используй rezhissura-golosa: подготовь партитуру под ElevenLabs. Исходный текст не меняй».
- «Сделай раскадровку на 8 сцен с неизменным персонажем, затем JSON только для кадров с движением».
- «Подготовь полный сценарный план и производственный маршрут, пока не генерируй медиа».

## Изменения

См. [MIGRATION.md](MIGRATION.md). Интеграции подбираются по фактическому доступу: анализ загруженного видео, изображения, веб-поиск, vidIQ, файловые и программные инструменты. Flow, HeyGen, ElevenLabs, Remotion и текущий редактор **не заменяются автоматически**. Адаптация не означает, что эти сервисы подключены или оплачены.

## Проверка структуры

```bash
python3 tools/validate_skills.py
```

Для автономной проверки YAML нужен PyYAML. На Windows допустимо `py -3`. Проверка не публикует и не устанавливает навыки.

## Чужие проекты и лицензии

Авторские источники и ссылки сохранены внутри каждого скила. `rea-video` и `lemo-opuscar` в архив не включены; у них отдельные условия лицензирования. Их нужно проверять на закреплённой версии перед использованием, особенно коммерческим. Не считать материалы из этих репозиториев автоматически разрешёнными для распространения. Условия моделей меняются — даты старой сверки являются историческими заметками.

Лицензия исходных материалов — [MIT](LICENSE).

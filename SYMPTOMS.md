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
- Френдслоп, фарм и кооперативная прогрессия, после покупки команда играет так же / friendslop co-op progression, R.E.P.O., REPO, How to Fish, Content Warning | [[Core Loops Systems and Risk-Reward Tuning]]
- Сюжетный поворот в линейной игре, твист через действие, реакция на любопытство / playable plot twist, Pirate Software, Heartbound, Scawy Game, Fears to Fathom | [[Narrative Through Gameplay]]
- Attacks feel weightless with weak hit confirmation or sickening camera shake | [[Game Feel Juice Camera Shake and Audio-Visual Feedback]]
- Jumping feels floaty, sluggish, or misses ledge presses by one or two frames | [[Combat and Movement Tuning Frame Data and Jump Curves]]
- Enemy attacks feel unfair or unreadable during fast combat exchanges | [[Combat and Movement Tuning Frame Data and Jump Curves]]
- Players get lost in greyboxed spaces or doorways feel cramped for the camera | [[Level Design Metrics ProBuilder Greyboxing and Spatial Flow]]
- Combat encounters feel flat without tension peaks, flanking choices, or breathers | [[Encounter Pacing Enemy Roles and Arena Geometry]]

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
- Лифт сам везёт на этаж, катсцена отбирает управление, нельзя нажать кнопки лифта / elevator steals player agency | [[Player Agency, Embodiment and Environmental Interactivity]]
- Скучные мини-игры, мини-миссии, всё по кнопке E, перегруженные интерактивные механики / minigames and short interactive tasks | [[Interaction Depth and Systemic Object Design]]
- Анимация взаимодействия от первого лица, рука мимо предмета, момент контакта / first-person hand and prop contact | [[Secondary Motion and Reactive Objects]]
- Декоративная кнопка не реагирует, сломан переключатель, повторное нажатие / inert buttons systemic object states | [[Interaction Depth and Systemic Object Design]]
- Слишком много катсцен или затянутое ожидание, потеря управления после пропуска / cutscene spam dead time pacing | [[Gameplay Pacing, Dead Time and Cinematic Transitions]]
- Долгая нудная поездка на самокате до 14 школы, скучно ехать по пустой дороге / boring scooter ride travel skip | [[Meaningful Traversal and Travel Compression]]
- Компьютер показывает катсцену вместо рабочей ОС, нельзя открыть программу и скачать файл / diegetic computer desktop app | [[Diegetic Computers, Operating Systems and Interactive Devices]]
- Не изучены визуальные референсы, нужны подбор изображений и мудборд / gather visual references from screenshots | [[Visual Research and Reference Gathering]]
- Ассет шит, лист ассетов и ракурсы для моделирования в Blender / asset sheet model sheet concept art turnaround | [[Concept Art, Asset Sheets and Reference-Driven Modeling]]
- Где скачать готовые бесплатные 3D модели с текстурами, риги и анимации, лицензия ассетов itch.io / find free textured 3D models rigged characters animation packs asset sourcing and reuse | [[From Blockout to Production-Ready Assets]]
- Вместо моделей кубы и блоки, остались заглушки, low poly / replace placeholder primitives after blockout | [[From Blockout to Production-Ready Assets]]
- Сравнить скриншот Play Mode с референсом до и после, визуальные расхождения / reference comparison recapture | [[Visual Fidelity and Reference Comparison]]
- Стиль интерфейса по фото, интерфейс не попал в стилистику Voices of the Void VotV, шаблонные карточки / UI style mismatch typography layout | [[UI Art Direction, Reference Analysis and Visual Fidelity]]
- ИИ всё упрощает ради экономии токенов, халтура и незаконченная работа / agent shortcuts scope cutting creative quality | [[AI Agent Execution Discipline and Creative Quality Standards]]

## Immersion, UI and project continuity
- У локаций и меню нет общего стиля, нужна доска эстетики / aesthetic board art bible | [[Visual Identity and Aesthetic Boards]]
- Жёлтый интерфейс, цвета и желтизна во всех экранах, белый стал кремовым / yellow tint amber bias color cast | [[Color Psychology and Palette Design]]
- Шаблонный ИИ интерфейс, фон на каждом элементе, всё залито фоном, UIStroke на каждом элементе, везде фоны и градиенты, нет fade и бликов / excessive UI borders fills static menu | [[UI Game Feel and Interaction Feedback]]
- Бенчмарки Blender 36 сцен, сравнение с Vault и без, подвал амбар мастерская / Blender scene benchmarks cellar barn workshop A/B first frame | [[Blender Scene Benchmarks and Visual Decisions]]
- PSX пропала дорожка и калитка в тенях, тёмный передний план / PSX gate path lost in shadows dark foreground | [[Blender Scene Benchmarks and Visual Decisions]]
- VHS мастерская окно ярче CRT, не видно следов работы, полки забиты коробками / VHS workshop window overpowers CRT repetitive shelves | [[Blender Scene Benchmarks and Visual Decisions]]
- Воксельный поручень висит хотя крепёж есть, ромбы на дальнем склоне / voxel handrail hidden brackets ridge checkerboard | [[Blender Scene Benchmarks and Visual Decisions]]
- В кадре не видно главного, локация не рассказывает историю / composition focal hierarchy visual storytelling | [[Visual Storytelling and Composition QA]]
- Неживой NPC смотрит в пустоту, нет реакции на игрока / gaze eye contact idle breathing | [[Character Presence and Microanimations]]
- Предметы двигаются как приклеенные, жидкость не колышется / secondary motion follow through inertia | [[Secondary Motion and Reactive Objects]]
- Звуки окружения, пустая звуковая среда, не слышно локацию / environmental audio soundscape room tone | [[Environmental Audio and Soundscapes]]
- Постоянная музыка убивает атмосферу, нужна тишина / silence emotional sound design | [[Silence and Emotional Sound Design]]
- Сюжет существует только в записках, история не связана с действиями / narrative through gameplay | [[Narrative Through Gameplay]]
- Хоррор не пугает без скримеров, нет напряжения / psychological horror suspense | [[Psychological Horror and Tension Design]]
- Нечего исследовать, нет секретов и загадок / secrets and curiosity hidden content | [[Curiosity, Secrets and Discovery]]
- Ложный выбор, разные кнопки с одним исходом / meaningful choices consequences | [[Meaningful Choices and Consequences]]
- Мир стерильный, история окружения не чувствуется / sensory storytelling immersion | [[Sensory Storytelling and Immersion]]
- Игрок застрял в пазле или подсказка мешает исследованию / adaptive hint invisible tutorial | [[Invisible Tutorials and Adaptive Hints]]
- Новый чат забыл решения и текущий прогресс, как передать контекст / project memory handoff | [[Persistent Project Memory]]
- Новый проект, вопросы перед началом игры, анкета GDD, интервью с автором / new project kickoff interview questionnaire | [[Living Game Design Documents]]
- Библиотека стилей, не смешивать ассеты, Scawy Game, Gamble With Your Friends, Fears to Fathom / style library | [[Visual Identity and Aesthetic Boards]]
- Как вести живой диздок и журнал решений / living GDD design decisions | [[Living Game Design Documents]]
- Нужна матрица механик, событий и параметров / systemic content mechanics matrix | [[Systemic Content and Mechanics Matrices]]

## 2D, Multiplayer, Localization and Steamworks SDK
- Размытый или дрожащий пиксель-арт, конфликтуют PixelPerfectCamera в URP, SpriteAtlas V2 или две системы 2D физики / pixel art blurry tilemap ruletile physics2d | [[Unity 6 2D Pipeline Sprites Tilemaps and Physics]]
- Рассинхрон мультиплеера, конфликт порта 7979, выбор между NGO и Unity Netcode ghosts, лаги и prediction / multiplayer desync authority rollback mppm | [[Unity 6 Multiplayer Netcode Authority and Replication]]
- Текст вылезает в локализации, видны сообщения No translation found, нет кириллицы или CJK глифов, RTL верстка / localization overflow missing translation tmp font cjk | [[Unity 6 Localization TextMeshPro Fonts and RTL Pipelines]]
- Как настроить SteamPipe депоты, vdf скрипты, Steam Auto-Cloud против ISteamRemoteStorage, ачивки офлайн или Steam Deck Verified / steamworks depot vdf cloud save deck verified | [[Steamworks SDK Integration Builds Depots and Cloud Saves]]
- Мешанина стилей в Blender, чужие паки с itch.io не сочетаются, неон казино и вывески LUCKY CLUB в подвале, левитируют предметы на столе, пересечения чемодана/коробок, простые лестница трубы дверь, белые блоки коллайдеров / blender scene harmonization floating clipping stairs pipes neon | [[Blender Scene Assembly Style Harmonization and Spatial QA]]
- Балясины не достают до перил и висит зазор, проступи торчат и полосят тетиву, плоская дверь как из Roblox поверх сплошной стены, обручи клиппят в бочку / baluster handrail air gap stair stringer zebra door cutout barrel hoops | [[Blender Scene Assembly Style Harmonization and Spatial QA]]
- Вымытые тени под ящиками и столом, лампа наверху не светит, glTF игнорирует поворот Euler, стекло прожектора стало серым матовым, чёрные кубы z-fighting в вокселях, плоский экран CRT / washed contact shadows gltf quaternion opaque glass crt island voxel z-fighting read_factory_settings | [[Blender Scene Assembly Style Harmonization and Spatial QA]]
- Cozy LowPoly выглядит как непрогруженные текстуры, смешаны глянцевые пузырьки с гранёными тыквами и фотореалистичным камнем / cozy lowpoly missing textures faceted painterly shading clash | [[Blender Scene Assembly Style Harmonization and Spatial QA]]
- Пластиковые глянцевые стулья и пересвеченный стол в мультяшном стиле Toon, нужно матово как в How to Fish / Lucky Bait Casino без обводок / plastic glossy toon chairs over-lit blown out tabletop How to Fish matte no outlines | [[Blender Scene Assembly Style Harmonization and Spatial QA]]
- Воксельная бочка не сочетается с простыми гладкими коробками и пустым стендом, чёрный столб забора в Cycles, пурпурные текстуры PSX FBX, улетевшие колпачки столбов, сборный glTF лист деревьев / voxel barrel smooth box density mismatch black coplanar fence post magenta PSX FBX textures floating Fence_Cap poly haven gltf showcase sheet | [[Blender Scene Assembly Style Harmonization and Spatial QA]]
- Мало травы и деревьев в открытой сцене, пустой горизонт за горами, сорняки пробивают калитку или забор, исчезли инстансированные деревья, чёрные прямоугольные дыры в воксельных горах / sparse grass trees empty horizon behind hills weeds clipping gate fence shrub_01 single mesh instance_hierarchy vanished trees black voxel ridge z-fighting holes charcoal grass | [[Blender Scene Assembly Style Harmonization and Spatial QA]]
- Персонаж проваливается под пол или дергается при ходьбе / character falls through floor tunneling jitters when walking | [[Unity 6 3D Gameplay Physics CharacterController Rigidbody Interpolation and Sweeps]]
- Картинка мыльная, текстуры размытые и материалы блестят как пластик / blurry texture glossy plastic material sheen | [[Unity 6 URP PBR Channel Packing and Mask Maps]]
- Игра тормозит, фризит или проседает FPS из-за GC спайков / game lags freezes stutters gc spikes drops frames | [[Unity 6 Memory Management GC Elimination and Addressables Budgets]]
- Выгорание и не могу доделать инди игру до релиза, разросся скоуп / burnout cannot finish indie game scope creep shipping | [[Indie Production Discipline Warmup and Finishing Games]]
- Пустой центр комнаты, равномерно раскиданный хлам, однотипные ящики, плавающие пропсы при расстановке по XYZ / empty center floor confetti scatter cloned crates raw XYZ floating set dressing cluttering | [[Environment Set Dressing Cluttering and Relational Scene Layout]]
- Плоский свет 1:1, конкурирующие лампы, чёрный прямоугольник вместо дверного проёма, пересвеченный AgX альбедо / flat 1:1 lighting key-to-fill ratios competing lamps pitch-black doorway cutout AgX albedo bounds | [[URP Atmospheric Lighting Post-Processing and Readability]]
- Полки забиты коробками без логики рабочей зоны и свободных проходов / cluttered shelves missing vignette clearances door swing | [[Environment Set Dressing Cluttering and Relational Scene Layout]]

# Practical Skills

Набор навыков для AI-чат-ботов и агентов. Навыки собраны на основе практических идей из книг и помогают применить их к конкретным задачам: от разбора бизнес-модели и переговоров до ревью кода и оценки вероятностей.

## Каталог навыков и книг

<table>
  <tr>
    <td align="center" width="33%"><a href="assets/book-covers/original/mba.png"><img src="assets/book-covers/preview/mba.jpg" alt="Обложка книги Сам себе MBA" width="140"></a><br><strong>Сам себе MBA</strong><br>Джош Кауфман</td>
    <td align="center" width="33%"><a href="assets/book-covers/original/clean-code.jpg"><img src="assets/book-covers/preview/clean-code.jpg" alt="Обложка книги Чистый код" width="140"></a><br><strong>Чистый код</strong><br>Роберт Сесил Мартин</td>
    <td align="center" width="33%"><a href="assets/book-covers/original/investment.png"><img src="assets/book-covers/preview/investment.jpg" alt="Обложка книги Инвестировать — это просто" width="140"></a><br><strong>Инвестировать — это просто</strong><br>Владимир Савенок</td>
  </tr>
  <tr>
    <td align="center" width="33%"><a href="assets/book-covers/original/negotiation.jpg"><img src="assets/book-covers/preview/negotiation.jpg" alt="Обложка книги Никаких компромиссов" width="140"></a><br><strong>Никаких компромиссов</strong><br>Крис Восс, Тал Рэз</td>
    <td align="center" width="33%"><a href="assets/book-covers/original/prediction.jpg"><img src="assets/book-covers/preview/prediction.jpg" alt="Обложка книги Думай медленно — предсказывай точно" width="140"></a><br><strong>Думай медленно — предсказывай точно</strong><br>Филип Тетлок, Дэн Гарднер</td>
    <td align="center" width="33%"><a href="assets/book-covers/original/rat.jpg"><img src="assets/book-covers/preview/rat.jpg" alt="Обложка книги Как быть крысой" width="140"></a><br><strong>Как быть крысой</strong><br>Йооп Сгрийверс</td>
  </tr>
</table>

Нажмите на превью, чтобы открыть исходный файл обложки. Уменьшенные копии для мозаики и исходные файлы лежат в `assets/book-covers/preview/` и `assets/book-covers/original/`; названия книг в таблице ведут на страницы издателей.

В колонке «Файлы навыка» первым указан `SKILL.md`, затем пронумерованы ссылки на остальные файлы внутри папки навыка.

| Навык | Книга-основа | Файлы навыка | Для чего нужен |
|---|---|---|---|
| `mba` | [«Сам себе MBA»](https://www.mann-ivanov-ferber.ru/catalog/product/personal-mba/): самообразование на 100%<br>Джош Кауфман | [SKILL.md](.agents/skills/mba/SKILL.md)<br>1. [references/cash.md](.agents/skills/mba/references/cash.md)<br>2. [references/decisions.md](.agents/skills/mba/references/decisions.md)<br>3. [references/delivery.md](.agents/skills/mba/references/delivery.md)<br>4. [references/diagnosis.md](.agents/skills/mba/references/diagnosis.md)<br>5. [references/economics.md](.agents/skills/mba/references/economics.md)<br>6. [references/improvement.md](.agents/skills/mba/references/improvement.md)<br>7. [references/learning.md](.agents/skills/mba/references/learning.md)<br>8. [references/market.md](.agents/skills/mba/references/market.md)<br>9. [references/marketing.md](.agents/skills/mba/references/marketing.md)<br>10. [references/metrics.md](.agents/skills/mba/references/metrics.md)<br>11. [references/pricing.md](.agents/skills/mba/references/pricing.md)<br>12. [references/reflection.md](.agents/skills/mba/references/reflection.md)<br>13. [references/sales.md](.agents/skills/mba/references/sales.md)<br>14. [references/self.md](.agents/skills/mba/references/self.md)<br>15. [references/systems.md](.agents/skills/mba/references/systems.md)<br>16. [references/team.md](.agents/skills/mba/references/team.md)<br>17. [references/validation.md](.agents/skills/mba/references/validation.md)<br>18. [references/value.md](.agents/skills/mba/references/value.md)<br>19. [agents/openai.yaml](.agents/skills/mba/agents/openai.yaml) | Разбирать бизнес-идеи, рынки, ценность продукта, продажи, ценообразование, экономику и работу команды. |
| `clean-code` | [«Чистый код»](https://www.piter.com/collection/kompyutery-i-internet/product/chistyy-kod-sozdanie-analiz-i-refaktoring-biblioteka-programmista-45ccca): создание, анализ и рефакторинг<br>Роберт Сесил Мартин | [SKILL.md](.agents/skills/clean-code/SKILL.md)<br>1. [references/boundaries.md](.agents/skills/clean-code/references/boundaries.md)<br>2. [references/classes.md](.agents/skills/clean-code/references/classes.md)<br>3. [references/comments.md](.agents/skills/clean-code/references/comments.md)<br>4. [references/concurrency.md](.agents/skills/clean-code/references/concurrency.md)<br>5. [references/errors.md](.agents/skills/clean-code/references/errors.md)<br>6. [references/formatting.md](.agents/skills/clean-code/references/formatting.md)<br>7. [references/functions.md](.agents/skills/clean-code/references/functions.md)<br>8. [references/names.md](.agents/skills/clean-code/references/names.md)<br>9. [references/objects.md](.agents/skills/clean-code/references/objects.md)<br>10. [references/refactoring.md](.agents/skills/clean-code/references/refactoring.md)<br>11. [references/review.md](.agents/skills/clean-code/references/review.md)<br>12. [references/simple-design.md](.agents/skills/clean-code/references/simple-design.md)<br>13. [references/systems.md](.agents/skills/clean-code/references/systems.md)<br>14. [references/tests.md](.agents/skills/clean-code/references/tests.md)<br>15. [agents/openai.yaml](.agents/skills/clean-code/agents/openai.yaml) | Писать и улучшать читаемый код, проводить ревью, находить запахи и выбирать безопасные шаги рефакторинга. |
| `investment` | [«Инвестировать — это просто»](https://www.mann-ivanov-ferber.ru/catalog/product/v-savenok/): руководство по эффективному управлению капиталом<br>Владимир Савенок | [SKILL.md](.agents/skills/investment/SKILL.md)<br>1. [references/abroad.md](.agents/skills/investment/references/abroad.md)<br>2. [references/alternatives.md](.agents/skills/investment/references/alternatives.md)<br>3. [references/behavior.md](.agents/skills/investment/references/behavior.md)<br>4. [references/bonds.md](.agents/skills/investment/references/bonds.md)<br>5. [references/cases.md](.agents/skills/investment/references/cases.md)<br>6. [references/currencies.md](.agents/skills/investment/references/currencies.md)<br>7. [references/deposits.md](.agents/skills/investment/references/deposits.md)<br>8. [references/funds.md](.agents/skills/investment/references/funds.md)<br>9. [references/income.md](.agents/skills/investment/references/income.md)<br>10. [references/insurance.md](.agents/skills/investment/references/insurance.md)<br>11. [references/metals.md](.agents/skills/investment/references/metals.md)<br>12. [references/plan.md](.agents/skills/investment/references/plan.md)<br>13. [references/property.md](.agents/skills/investment/references/property.md)<br>14. [references/rebalance.md](.agents/skills/investment/references/rebalance.md)<br>15. [references/risk.md](.agents/skills/investment/references/risk.md)<br>16. [references/start.md](.agents/skills/investment/references/start.md)<br>17. [references/stocks.md](.agents/skills/investment/references/stocks.md)<br>18. [agents/openai.yaml](.agents/skills/investment/agents/openai.yaml)<br>19. [scripts/rebalance.py](.agents/skills/investment/scripts/rebalance.py) | Планировать личный портфель, разбираться в инструментах, рисках и ребалансировке. |
| `negotiation` | [«Никаких компромиссов»](https://bombora.ru/book/80908/): веди переговоры так, словно от них зависит твоя жизнь<br>Крис Восс, Тал Рэз | [SKILL.md](.agents/skills/negotiation/SKILL.md)<br>1. [references/ackerman.md](.agents/skills/negotiation/references/ackerman.md)<br>2. [references/black-swans.md](.agents/skills/negotiation/references/black-swans.md)<br>3. [references/calibrated-questions.md](.agents/skills/negotiation/references/calibrated-questions.md)<br>4. [references/compensation.md](.agents/skills/negotiation/references/compensation.md)<br>5. [references/empathy.md](.agents/skills/negotiation/references/empathy.md)<br>6. [references/framing.md](.agents/skills/negotiation/references/framing.md)<br>7. [references/implementation.md](.agents/skills/negotiation/references/implementation.md)<br>8. [references/listening.md](.agents/skills/negotiation/references/listening.md)<br>9. [references/no-and-follow-up.md](.agents/skills/negotiation/references/no-and-follow-up.md)<br>10. [references/one-sheet.md](.agents/skills/negotiation/references/one-sheet.md)<br>11. [references/practice.md](.agents/skills/negotiation/references/practice.md)<br>12. [references/styles-and-pressure.md](.agents/skills/negotiation/references/styles-and-pressure.md)<br>13. [references/summary.md](.agents/skills/negotiation/references/summary.md)<br>14. [agents/openai.yaml](.agents/skills/negotiation/agents/openai.yaml) | Готовиться к сложным разговорам, слушать, задавать вопросы и вырабатывать договорённости. |
| `prediction` | [«Думай медленно — предсказывай точно»](https://ast.ru/book/dumay-medlenno-predskazyvay-tochno-723909/): искусство и наука предвидеть опасность<br>Филип Тетлок, Дэн Гарднер | [SKILL.md](.agents/skills/prediction/SKILL.md)<br>1. [references/base-rates.md](.agents/skills/prediction/references/base-rates.md)<br>2. [references/decisions.md](.agents/skills/prediction/references/decisions.md)<br>3. [references/fermi.md](.agents/skills/prediction/references/fermi.md)<br>4. [references/horizons.md](.agents/skills/prediction/references/horizons.md)<br>5. [references/perspectives.md](.agents/skills/prediction/references/perspectives.md)<br>6. [references/practice.md](.agents/skills/prediction/references/practice.md)<br>7. [references/probabilities.md](.agents/skills/prediction/references/probabilities.md)<br>8. [references/question.md](.agents/skills/prediction/references/question.md)<br>9. [references/scoring.md](.agents/skills/prediction/references/scoring.md)<br>10. [references/teams.md](.agents/skills/prediction/references/teams.md)<br>11. [references/updating.md](.agents/skills/prediction/references/updating.md)<br>12. [agents/openai.yaml](.agents/skills/prediction/agents/openai.yaml) | Формулировать проверяемые прогнозы, оценивать вероятности, обновлять мнение и разбирать точность прогнозов. |
| `rat` | [«Как быть крысой»](https://www.olbuss.ru/catalog/kak-byt-krysoy-iskusstvo-intrig-i-vyzhivaniya-na-rabote/): искусство интриг и выживания на работе<br>Йооп Сгрийверс | [SKILL.md](.agents/skills/rat/SKILL.md)<br>1. [references/arena.md](.agents/skills/rat/references/arena.md)<br>2. [references/direct.md](.agents/skills/rat/references/direct.md)<br>3. [references/endgame.md](.agents/skills/rat/references/endgame.md)<br>4. [references/indirect.md](.agents/skills/rat/references/indirect.md)<br>5. [references/initiative.md](.agents/skills/rat/references/initiative.md)<br>6. [references/interests.md](.agents/skills/rat/references/interests.md)<br>7. [references/language.md](.agents/skills/rat/references/language.md)<br>8. [references/networks.md](.agents/skills/rat/references/networks.md)<br>9. [references/opening.md](.agents/skills/rat/references/opening.md)<br>10. [references/power.md](.agents/skills/rat/references/power.md)<br>11. [references/reputation.md](.agents/skills/rat/references/reputation.md)<br>12. [references/test.md](.agents/skills/rat/references/test.md)<br>13. [references/tradition.md](.agents/skills/rat/references/tradition.md)<br>14. [agents/openai.yaml](.agents/skills/rat/agents/openai.yaml) | Разбирать влияние и интересы на работе, распознавать офисные конфликты и выбирать стратегию действий. |

## Методология

Навыки создавались как практические руководства для AI-чат-бота или агента, а не как конспекты, привязанные к конкретному изданию. В основе — идеи указанных книг, изложенные своими словами и организованные вокруг задач пользователя.

Исходные запросы приведены ниже в универсальной форме: название книги и имя навыка можно заменить под конкретную задачу. Первый промпт использовался с Astra 6.3, второй — с Luna 6.

**Создание навыка**

```text
На основе книги «<название книги>» создай навык `<skill-name>` для AI-чат-ботов и агентов.

Не складывай весь материал в один SKILL.md. Вынеси подробности в подчинённые Markdown-файлы по темам и добавь из SKILL.md ссылки на нужные файлы.
```

**Самодостаточные материалы**

```text
В файлах .md в папке references не ссылайся на страницы, строки и главы книги: исходный текст книги при использовании навыка будет недоступен.

Сделай навык самодостаточным: каждый тематический файл должен содержать достаточно контекста для понимания и применения описанного подхода.
```

Эти требования задают общую структуру набора:

- `SKILL.md` описывает назначение навыка, порядок работы и помогает выбрать нужную тему.
- Файлы `references/*.md` раскрывают отдельные темы и содержат достаточно контекста для применения без книги.
- Внутренние ссылки ведут к другим файлам навыка, а не к страницам или главам источника.
- Примеры, формулировки и инструкции ориентированы на применение в реальных задачах.

## Структура

```text
.agents/skills/
  <skill-name>/
    SKILL.md
    references/
      <topic>.md
    agents/                 # метаданные, если нужны конкретной среде
    scripts/                # вспомогательные инструменты, если нужны навыку
```

Чтобы изучить навык, откройте его `SKILL.md`, затем перейдите по ссылкам на нужные тематические материалы. Например, инструменты для ребалансировки находятся в папке `scripts` навыка `investment`.

## Использование

Скопируйте папку нужного навыка в каталог `.agents/skills/` вашего проекта или AI-среды. Например:

```text
.agents/skills/negotiation/
```

После подключения AI-чат-бот или агент может использовать навык по инструкциям в `SKILL.md` и тематических файлах. Нужен инструмент, который умеет читать эти Markdown-файлы и подключать их как инструкции или контекст. Набор не включает исходные книги; для применения навыков обращаться к ним не требуется.

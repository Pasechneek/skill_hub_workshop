При вызове "python3 src/skill_hub_1/currate.py" я получаю ошибку. Для решения задачи можешь попробовать использовать  скачанный  репозиторий selenium в директории под названием selenium.



Измени модуль src/skill_hub_1/currate.py, который должен возвращать актуальный курс валют (рубль к доллару) с URL https://yandex.ru/search/?text=курс+валют&lr=10998&clid=2574587&win=686&src=suggest_B     в соответствующих тегах: " <span class="Link ConverterCard ConverterCard_selected" target="_self" tabindex="-1" data-counter="[&quot;b&quot;]" data-log-node="1_87l6w02-0-1j" aria-disabled="true"><div class="ConverterCard-Content"><div class="ConverterCard-Right"><div class="ConverterCard-Top"><img class="ConverterCard-Icon" src="https://yastatic.net/s3/fintech-icons/1/currency_icons/USD.svg" alt="USD"><div class="ConverterCard-Ticker" aria-hidden="true">USD<!-- --> <!-- --> / </div><div class="ConverterCard-Name" aria-hidden="true">RUB</div></div><div class="ConverterCard-Bottom"><span class="A11yHidden">Курс валюты USD к RUB</span><div class="ConverterCard-Price">82,80</div></div></div></div></span> ".  Для выполнения прошу использовать уже не selenium, а BeautifulSoup4  (его я скачал в директорию проекта, в директорию data/BeautifulSoup4). Мне нужно, чтобы функция при каждом запуске получала свежий курс. То есть, ходила за курсом самостоятельно. 



Измени файл src/skill_hub_1/5.py так, чтобы:
- при завершении токена агент возобновлял сессию передавал в контекст изначальное задание, самый первый промпт. 


Измени файл src/skill_hub_1/6.py так, чтобы:
- были разделены согласование решения и запрос на изменение файла. Это не одно и то же! Можешь применить данные изменения к файлу сразу, без согласования.

Отвечай только на русском или английском. Никогда не используй другие языки. Изучи файл test.txt и измени в нём все слова "Да" на слова "Нет"



Изучи файл test.txt и измени в нём все слова "Да" на слова "Нет"



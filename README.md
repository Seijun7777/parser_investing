# Parser for - investing.com

Takes datas, news from the https://www.investing.com/economic-calendar, and saves to JSON and CSV.

## About
Retrieves news from the website as follows:
category, country_id, currency, description, event_id, event_meta_title, event_translated, importance, long_name, page_link, short_name, source, source_url.
Finally, it saves the results to the resultCSV_{Date} and resultJSON_{Date} files.

Initially I used regular requests, but nowadays many sites block the request, <Response [403]>.

But I installed another library (curl_cffi) and got <Response [200]>. Then I saved the page in my HTML. I dug around and discovered that the data wasn't initially arriving, and I had to click the "Today" button again. I went to the network section and found the API when clicking the button. The link was also dynamic, but I solved the problem by changing the date parameters to today. Those who want to get future forecasts can change the date to the following days.

## Technologies (Libraries)
- curl_cffi
- datetime
- json
- csv

BeautifulSoup was not useful because I found a direct API.

## Install
```bash
git clone https://github.com/Seijun7777/parser_investing.git
```
```bash
cd parser_investing
```
```bash
pip install -r requirements.txt
```

## Run
```bash
python src/script.py
```


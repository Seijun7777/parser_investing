from curl_cffi import requests
from datetime import datetime, timezone, timedelta, date
import json
import csv

# Function to get news from investing.com
def ParseNews():
    # Requests from curl_cffi helps to get response 200 from the site
    r = requests.get("https://www.investing.com/economic-calendar", impersonate="chrome136")

    # with open('news.html', 'w', encoding='utf-8') as file:
    #     file.write(r.text)

    # Configuring the time zone to Tashkent, You can change it
    tz = timezone(timedelta(hours=5))
    now = datetime.now(tz)

    # URL API was found from the html document
    url = f"https://endpoints.investing.com/pd-instruments/v1/calendars/economic/events/occurrences?domain_id=1&limit=200&start_date={now.strftime('%Y-%m-%dT00:00:00.000')}%2B05%3A00&end_date={now.strftime('%Y-%m-%dT23:59:59.999')}%2B05%3A00&country_ids=25,32,6,37,72,22,17,39,14,10,35,43,36,110,11,26,12,4,5,56"

    result = requests.get(url).json()

    # Record to JSON
    with open(f"resultJSON_{date.today()}.json", "w", encoding='utf-8') as file:
        json.dump(result, file, ensure_ascii=False, indent=4)

    # Record to CSV
    with open(f"resultCSV_{date.today()}.csv", 'w', encoding='utf-8') as file:
        writer = csv.writer(file, delimiter=';')
        arrDatas = result["events"]
        writer.writerow(arrDatas[0].keys())
        for i in arrDatas:
            i.pop('event_type', None)
            writer.writerow(i.values())

def main():
    ParseNews()

if __name__ == '__main__':
    main()
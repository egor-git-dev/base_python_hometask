import datetime
from datetime import date

from bs4 import BeautifulSoup


def get_reports(html: str, start_date: date, end_date: date) -> list[tuple[str, date]]:
    """
    Возвращает список ссылок на отчёты из HTML за указанный диапазон дат.
    Каждый элемент — кортеж (url, date), где url — URL отчёта,
    date — дата, извлечённая из имени файла.
    """
    results = []
    soup = BeautifulSoup(html, "html.parser")
    links = soup.find_all("a", class_="accordeon-inner__item-title link xls")

    for link in links:
        href = link.get("href")
        if not href:
            continue

        href = href.split("?")[0]
        if not is_oil_report_link(href):
            continue

        report_date = extract_date_from_href(href)
        if report_date is None:
            continue
        if start_date <= report_date <= end_date:
            report_url = build_absolute_url(href)
            results.append((report_url, report_date))

    return results


def is_oil_report_link(href: str | None) -> bool:
    return href is not None and "/upload/reports/oil_xls/oil_xls_" in href and href.endswith(".xls")

    
def extract_date_from_href(href: str) -> date | None:
    href_parts = href.split("oil_xls_")
    if len(href_parts) == 2:
        try:
            return datetime.datetime.strptime(href_parts[1][:8], "%Y%m%d").date()
        except ValueError:
            return None
    return None


def build_absolute_url(href: str) -> str:
    return href if href.startswith("http") else f"https://spimex.com{href}"
    
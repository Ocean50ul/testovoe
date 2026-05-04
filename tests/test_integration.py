from metrics_handler.utils import load_csv, parse_data
from metrics_handler.reports import IMPLEMENTED_REPORTS


def test_stats():
    paths = ["./tests/fixtures/stats1.csv", "./tests/fixtures/stats2.csv"]
    csv_data = load_csv(paths)

    report = IMPLEMENTED_REPORTS["clickbait"]

    parsed_data = parse_data(csv_data, report)

    assert parsed_data[0] == ["title", "ctr", "retention_rate"]
    assert parsed_data[1] == ["Секрет который скрывают тимлиды", 25, 22]
    assert parsed_data[2] == ["Почему продакшн упал в пятницу вечером", 24, 21]
    assert parsed_data[3] == ["Как я неделю не мыл кружку и выгорел", 23, 25]
    assert parsed_data[4] == ["Как я спал по 4 часа и ничего не понял", 22.5, 28]
    assert parsed_data[5] == ["Что будет если удалить папку lib", 22, 29]
    assert parsed_data[6] == ["Как я задолжал ревьюеру 1000 строк кода", 21, 35]
    assert parsed_data[7] == ["Я закоммитил пароль на гитхаб", 20.5, 32]
    assert parsed_data[8] == [
        "Как я фиксил баг три дня и нашёл лишнюю запятую",
        19.5,
        34,
    ]
    assert parsed_data[9] == ["Купил джуну макбук и он уволился", 19, 38]
    assert parsed_data[10] == ["Я бросил IT и стал фермером", 18.2, 35]
    assert parsed_data[11] == ["Проснулся в 5 утра и закрыл спринт", 17, 36]

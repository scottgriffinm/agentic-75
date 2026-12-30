MINUTE, HOUR, DAY = 60, 3600, 86400


def show(city="Paris"):
    try:
        return forecasts.forecast(city)
    except Exception:
        return None


def visit(*cities):
    for city in cities:
        show(city)


def requests(*cities):
    before = len(weather.asked)
    visit(*cities)
    return len(weather.asked) - before


def many(count):
    return [f"City {n}" for n in range(count)]


@check(1, "New forecasts")
def asks_again_after_an_hour():
    first = show()
    clock.advance(HOUR + 1)
    return show()["high"] != first["high"]


@check(1, "New forecasts")
def a_new_forecast_is_good_for_an_hour_too():
    show()
    clock.advance(HOUR + 1)
    show()
    clock.advance(HOUR - 1)
    return requests("Paris") == 0


@check(1, "New forecasts")
def looking_does_not_keep_a_forecast_good():
    first = show()
    clock.advance(HOUR - 10)
    show()
    clock.advance(20)
    return show()["high"] != first["high"]


@check(1, "Fewer requests")
def asks_once_within_an_hour():
    show()
    clock.advance(HOUR - 1)
    return requests("Paris", "Paris") == 0


@check(1, "Fewer requests")
def capital_letters_do_not_matter():
    show("Paris")
    return requests("paris", "PARIS") == 0


@check(1, "Fewer requests")
def spaces_at_the_ends_do_not_matter():
    show("Paris")
    return requests("Paris ", " Paris") == 0


@check(2, "Saved cities")
def keeps_a_hundred():
    visit(*many(100))
    return requests(*many(100)) == 0


@check(2, "Saved cities")
def drops_the_one_not_looked_at_for_longest():
    visit(*many(100))
    visit("City 0", "Paris")
    return requests("City 0") == 0 and requests("City 1") == 1


@check(2, "Saved cities")
def keeps_the_latest_when_people_come_back_to_all():
    visit(*many(100), *many(100), "City 0", "Paris", "Paris")
    return requests("City 0") == 0


@check(2, "Saved cities")
def drops_only_one():
    visit(*many(100), "Paris")
    return requests(*many(100)[1:]) == 0


@check(2, "Saved cities")
def the_search_engine_does_not_push_out_what_people_use():
    people = many(20)
    visit(*people, *people)
    visit(*[f"Town {n}" for n in range(500)])
    return requests(*people) == 0


@check(2, "Saved cities")
def the_search_engine_can_come_after_every_look():
    visit("Paris", "Paris")
    clock.advance(HOUR + 1)
    show("Paris")
    visit(*[f"Town {n}" for n in range(500)])
    return requests("Paris") == 0


@check(2, "Saved cities")
def a_new_forecast_for_a_saved_city_drops_nothing():
    visit("City 0")
    clock.advance(HOUR - 10)
    visit(*many(100)[1:])
    clock.advance(20)
    show("City 0")
    return requests(*many(100)) == 0


@check(3, "Old forecasts")
def shows_the_last_one_when_the_service_is_down():
    first = show()
    clock.advance(2 * HOUR)
    weather.go_down()
    return show()["high"] == first["high"]


@check(3, "Old forecasts")
def says_it_is_old():
    show()
    clock.advance(2 * HOUR)
    weather.go_down()
    return show()["old"] is True


@check(3, "Old forecasts")
def never_shows_yesterdays():
    show()
    weather.go_down()
    for _ in range(36):
        clock.advance(HOUR)
        last = show()
    return last is None


@check(3, "Old forecasts")
def good_forecasts_are_not_called_old():
    show()
    clock.advance(2 * HOUR)
    show("Oslo")
    weather.go_down()
    show()
    fresh = show("Oslo")
    weather.come_back()
    clock.advance(20 * MINUTE)
    return not fresh.get("old") and not show().get("old")


@check(3, "Service problems")
def does_not_freeze_on_every_look():
    show()
    clock.advance(2 * HOUR)
    weather.go_down()
    show()
    clock.advance(10)
    return requests("Paris", "Paris", "Paris") == 0


@check(3, "Service problems")
def does_not_freeze_for_other_cities():
    weather.go_down()
    show()
    clock.advance(10)
    return requests("Oslo", "Rome") == 0


@check(3, "Service problems")
def asks_again_later():
    show()
    clock.advance(2 * HOUR)
    weather.go_down()
    show()
    weather.come_back()
    clock.advance(20 * MINUTE)
    return requests("Paris") == 1


@check(3, "Service problems")
def a_failed_request_drops_no_city():
    visit(*many(100))
    weather.go_down()
    show("Paris")
    return all(show(city) for city in many(100))


@check(3, "Service problems")
def says_when_there_is_nothing_to_show():
    weather.go_down()
    try:
        forecasts.forecast("Paris")
    except weather.Unavailable:
        return True

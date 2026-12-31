def invoice(id, amount, date="2027-01-04"):
    return {"id": f"INV-{id}", "amount": amount, "date": date}


def line(id, amount, text="", date="2027-01-06", **more):
    return {"id": id, "amount": amount, "text": text, "date": date, **more}


def same(result, paid=(), wrong=(), unpaid=(), unknown=()):
    pairs = lambda found: sorted((f"INV-{i}", b) for i, b in found)
    return (
        sorted(map(tuple, result["paid"])) == pairs(paid)
        and sorted(map(tuple, result["wrong"])) == pairs(wrong)
        and sorted(result["unpaid"]) == sorted(f"INV-{i}" for i in unpaid)
        and sorted(result["unknown"]) == sorted(unknown)
    )


@check(1, "Invoice numbers")
def however_people_write_them():
    texts = ["INV-1", "inv 2", "Inv.3", "Rent for INV4, thanks!", "INV - 5"]
    invoices = [invoice(n, 100 * n) for n in range(1, 6)]
    bank = [line(f"b{n}", f"{n}.00", text) for n, text in enumerate(texts, 1)]
    return same(matching.match(invoices, bank), paid=[(n, f"b{n}") for n in range(1, 6)])


@check(1, "Invoice numbers")
def one_number_inside_another():
    result = matching.match([invoice(100, 5000), invoice(1001, 5000)], [line("b1", "50.00", "INV-1001")])
    return same(result, paid=[(1001, "b1")], unpaid=[100])


@check(1, "Invoice numbers")
def a_number_we_never_sent():
    result = matching.match([invoice(1, 5000)], [line("b1", "50.00", "INV-2")])
    return same(result, unpaid=[1], unknown=["b1"])


@check(1, "Amounts")
def every_cent_counts():
    amounts = ["0.29", "19.99", "1,134.10", "4.35", "1,000,000.01", "8.2", "7"]
    values = [29, 1999, 113410, 435, 100000001, 820, 700]
    invoices = [invoice(n, value) for n, value in enumerate(values)]
    bank = [line(f"b{n}", amount, f"INV-{n}") for n, amount in enumerate(amounts)]
    return same(matching.match(invoices, bank), paid=[(n, f"b{n}") for n in range(7)])


@check(1, "Amounts")
def the_wrong_amount():
    result = matching.match([invoice(1, 5000)], [line("b1", "49.99", "INV-1")])
    return same(result, wrong=[(1, "b1")])


@check(1, "Amounts")
def paid_twice():
    result = matching.match([invoice(1, 5000)], [line("b1", "50.00", "INV-1"), line("b2", "50.00", "INV-1")])
    return same(result, wrong=[(1, "b1"), (1, "b2")])


@check(1, "Forgotten numbers")
def only_one_invoice_fits():
    result = matching.match([invoice(1, 5000), invoice(2, 7000)], [line("b1", "50.00", "Thanks")])
    return same(result, paid=[(1, "b1")], unpaid=[2])


@check(1, "Forgotten numbers")
def never_guess_between_two():
    result = matching.match([invoice(1, 5000), invoice(2, 5000)], [line("b1", "50.00", "Thanks")])
    other = matching.match([invoice(1, 5000)], [line("b1", "50.00"), line("b2", "50.00")])
    return same(result, unpaid=[1, 2], unknown=["b1"]) and same(other, unpaid=[1], unknown=["b1", "b2"])


@check(1, "Forgotten numbers")
def an_invoice_that_is_paid_is_not_an_option():
    result = matching.match([invoice(1, 5000), invoice(2, 5000)], [line("b1", "50.00", "Thanks"), line("b2", "50.00", "INV-2")])
    return same(result, paid=[(1, "b1"), (2, "b2")])


@check(1, "Forgotten numbers")
def only_within_two_weeks():
    invoices = [invoice(1, 100), invoice(2, 200), invoice(3, 300)]
    bank = [line("b1", "1.00", date="2027-01-18"), line("b2", "2.00", date="2027-01-19"), line("b3", "3.00", date="2027-01-03")]
    return same(matching.match(invoices, bank), paid=[(1, "b1")], unpaid=[2, 3], unknown=["b2", "b3"])


@check(2, "Paid together")
def several_invoices_at_once():
    invoices = [invoice(1, 5000), invoice(2, 7000), invoice(3, 100)]
    result = matching.match(invoices, [line("b1", "120.00", "INV-1 and INV-2")])
    return same(result, paid=[(1, "b1"), (2, "b1")], unpaid=[3])


@check(2, "Paid together")
def one_invoice_in_parts():
    result = matching.match([invoice(1, 5000)], [line("b1", "20.00", "INV-1 first half"), line("b2", "30.00", "INV-1 rest")])
    return same(result, paid=[(1, "b1"), (1, "b2")])


@check(2, "Paid together")
def both_at_the_same_time():
    invoices = [invoice(1, 5000), invoice(2, 7000)]
    bank = [line("b1", "100.00", "INV-1, INV-2"), line("b2", "20.00", "rest of INV-2")]
    return same(matching.match(invoices, bank), paid=[(1, "b1"), (2, "b1"), (2, "b2")])


@check(2, "Paid together")
def the_sum_is_wrong():
    invoices = [invoice(1, 5000), invoice(2, 7000)]
    result = matching.match(invoices, [line("b1", "110.00", "INV-1 INV-2")])
    return same(result, wrong=[(1, "b1"), (2, "b1")])


@check(2, "Paid together")
def the_same_number_twice_in_a_text():
    result = matching.match([invoice(1, 5000)], [line("b1", "50.00", "INV-1, invoice INV-1")])
    return same(result, paid=[(1, "b1")])


@check(3, "Every morning")
def the_same_line_again():
    books = matching.Books()
    books.add([invoice(1, 5000)], [line("b1", "50.00", "INV-1")])
    books.add([], [line("b1", "50.00", "INV-1")])
    books.add([invoice(1, 5000)], [])
    return same(books.report(), paid=[(1, "b1")])


@check(3, "Every morning")
def money_that_arrives_later():
    books = matching.Books()
    books.add([invoice(1, 5000)], [line("b1", "20.00", "INV-1")])
    first = same(books.report(), wrong=[(1, "b1")])
    books.add([], [line("b2", "30.00", "INV-1")])
    return first and same(books.report(), paid=[(1, "b1"), (1, "b2")])


@check(3, "Every morning")
def the_money_comes_before_the_invoice():
    books = matching.Books()
    books.add([], [line("b1", "50.00", "INV-1")])
    first = same(books.report(), unknown=["b1"])
    books.add([invoice(1, 5000)], [])
    return first and same(books.report(), paid=[(1, "b1")])


@check(3, "Returned payments")
def money_that_went_back():
    books = matching.Books()
    books.add([invoice(1, 5000)], [line("b1", "50.00", "INV-1")])
    books.add([], [line("b2", "-50.00", "RETURNED INV-1", returns="b1")])
    first = same(books.report(), unpaid=[1])
    books.add([], [line("b3", "50.00", "INV-1")])
    return first and same(books.report(), paid=[(1, "b3")])


@check(3, "Returned payments")
def the_return_comes_first():
    books = matching.Books()
    books.add([invoice(1, 5000)], [line("b2", "-50.00", "RETURNED", returns="b1")])
    books.add([], [line("b1", "50.00", "INV-1")])
    return same(books.report(), unpaid=[1])


@check(3, "Every morning")
def two_companies_do_not_mix():
    first, second = matching.Books(), matching.Books()
    first.add([invoice(1, 5000)], [])
    return same(second.report()) and same(first.report(), unpaid=[1])

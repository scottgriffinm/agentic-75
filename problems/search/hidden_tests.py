def shop(*products):
    """Add products as (name, description) or (name, description, extras), with their first word as the id."""
    for name, description, *more in products:
        catalog.add(name.split()[0].lower(), name, description, **(more[0] if more else {}))


SOCKS = ("Socks", "Wear these with shoes. Good for running shoes, old shoes and new shoes.")
RUNNING = ("Running shoes", "Light and fast.")
RED = ("Red shoes", "Made of leather.")


@check(1, "Best product first")
def a_name_beats_a_description():
    shop(SOCKS, RUNNING)
    return search.search("shoes") == ["running", "socks"]


@check(1, "Best product first")
def more_words_in_the_name_come_first():
    shop(("Leather care", "Keeps red shoes soft."), ("Classic shoes", "Red leather."), ("Red leather shoes", ""))
    return search.search("red leather shoes") == ["red", "leather", "classic"]


@check(1, "Best product first")
def ties_keep_the_order_of_the_catalog():
    shop(RUNNING, RED, ("Garden shoes", "Shoes, shoes, shoes."))
    return search.search("shoes") == ["running", "red", "garden"]


@check(1, "Right products")
def every_word_has_to_match():
    shop(RUNNING, RED)
    return search.search("red shoes") == ["red"]


@check(1, "Right products")
def only_whole_words_match():
    shop(("Persian carpet", "Handmade."), ("Toy car", "For children."))
    return search.search("car") == ["toy"]


@check(1, "Right products")
def punctuation_is_not_part_of_a_word():
    shop(("Socks", "Fits all shoes."), ("Laces", "For shoes, boots and skates."))
    return sorted(search.search("shoes")) == ["laces", "socks"]


@check(2, "Typing mistakes")
def one_letter_wrong_missing_or_extra():
    shop(RUNNING)
    return all(search.search(word) == ["running"] for word in ["shoos", "shos", "shoess", "hoes", "rshoes"])


@check(2, "Typing mistakes")
def two_mistakes_are_too_many():
    shop(RUNNING)
    return not any(search.search(word) for word in ["sheos", "shs", "shoooes", "shirt"])


@check(2, "Typing mistakes")
def short_words_match_exactly():
    shop(("Red hat", "Warm."), ("Bed", "Soft."))
    return search.search("red") == ["red"] and search.search("hut") == []


@check(2, "Typing mistakes")
def every_word_may_have_its_own_mistake():
    shop(RUNNING, RED)
    return search.search("runing shoos") == ["running"]


@check(2, "Exact matches first")
def an_exact_description_beats_a_mistyped_name():
    shop(("Boats", "Painted wood."), ("Polish", "For boots."))
    return search.search("boots") == ["polish", "boats"]


@check(2, "Exact matches first")
def mistyped_products_are_in_order_too():
    shop(SOCKS, RUNNING)
    return search.search("shoos") == ["running", "socks"]


@check(3, "Sold out")
def sold_out_products_come_last():
    shop((*RUNNING, {"sold_out": True}), SOCKS, RED)
    return search.search("shoes") == ["red", "socks", "running"]


@check(3, "Sold out")
def even_after_products_with_a_typing_mistake():
    shop(("Boots", "", {"sold_out": True}), ("Boats", ""))
    return search.search("boots") == ["boats", "boots"]


@check(3, "Sponsored")
def a_sponsored_product_goes_to_the_top():
    shop(RUNNING, RED, ("Trail shoes", "", {"sponsored": True}))
    return search.search("shoes") == ["trail", "running", "red"]


@check(3, "Sponsored")
def only_one_goes_to_the_top():
    shop(RUNNING, ("Trail shoes", "", {"sponsored": True}), RED, ("Golf shoes", "", {"sponsored": True}))
    return search.search("shoes") == ["trail", "running", "red", "golf"]


@check(3, "Sponsored")
def not_when_only_the_description_matches():
    shop(RUNNING, (*SOCKS, {"sponsored": True}))
    return search.search("shoes") == ["running", "socks"]


@check(3, "Sponsored")
def not_with_a_typing_mistake():
    shop(("Boots", ""), ("Boats", "", {"sponsored": True}))
    return search.search("boots") == ["boots", "boats"]


@check(3, "Sponsored")
def not_when_it_is_sold_out():
    shop(RUNNING, ("Trail shoes", "", {"sponsored": True, "sold_out": True}))
    return search.search("shoes") == ["running", "trail"]


@check(3, "Sponsored")
def the_next_one_takes_the_place():
    shop(RUNNING, ("Trail shoes", "", {"sponsored": True, "sold_out": True}), ("Golf shoes", "", {"sponsored": True}))
    return search.search("shoes") == ["golf", "running", "trail"]

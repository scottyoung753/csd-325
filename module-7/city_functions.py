def city_country(city, country, population=None, language=None):
    """Return a city, country, and optional population and language."""
    location = f"{city}, {country}"

    if population is not None:
        location += f" - population {population}"

    if language is not None:
        location += f", {language}"

    return location


if __name__ == "__main__":
    print(city_country("Santiago", "Chile"))
    print(city_country("Salem", "United States", 180000))
    print(city_country("Paris", "France", 2100000, "French"))
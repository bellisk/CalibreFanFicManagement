from random import randint

from calibre_utils import CalibreHelper


class MockCalibreHelper(CalibreHelper):
    def check_library(self):
        pass

    def search(
        self,
        saved_search=None,
        authors=None,
        urls=None,
        series=None,
        book_formats=None,
        exclude_book_formats=None,
        incomplete=False,
        after_date=False,
        before_date=False,
        exclude_identifier_types=None,
    ):
        if authors:
            return [str(i) for i in range(10)]
        elif series:
            return [str(i) for i in range(2)]

    def list_metadata(
        self,
        fields_to_show=None,
        identifiers_to_show=None,
        book_id=None,
        authors=None,
        urls=None,
        series=None,
        book_formats=None,
        incomplete=False,
    ):
        if authors:
            result = [
                {
                    "title": "test_title",
                    "url": f"https://archiveofourown.org/works/"
                    f"{randint(100, 100000)}",
                }
                for i in range(10)
            ]
            return result

        elif series:
            return [
                {
                    "title": "test_title",
                    "url": f"https://archiveofourown.org/works/{series[0][-1]}{i}",
                }
                for i in range(2)
            ]

from praktikum.database import Database


class TestDatabase:

    def test_available_buns_not_empty(self):
        db = Database()
        assert len(db.available_buns()) > 0

    def test_available_buns_returns_three(self):
        db = Database()
        assert len(db.available_buns()) == 3

    def test_available_ingredients_not_empty(self):
        db = Database()
        assert len(db.available_ingredients()) > 0

    def test_available_ingredients_returns_six(self):
        db = Database()
        assert len(db.available_ingredients()) == 6

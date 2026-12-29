import unittest
import string

from password_generator import (
    generate_password,
    generate_multiple_passwords
)


class TestPasswordGenerator(unittest.TestCase):

    def test_default_length(self):

        password = generate_password()

        self.assertEqual(len(password), 16)


    def test_custom_length(self):

        password = generate_password(length=25)

        self.assertEqual(len(password), 25)


    def test_uppercase_only(self):

        password = generate_password(
            16, True, False, False, False
        )

        self.assertTrue(password.isupper())


    def test_lowercase_only(self):

        password = generate_password(
            16, False, True, False, False
        )

        self.assertTrue(password.islower())


    def test_numbers_only(self):

        password = generate_password(
            16, False, False, True, False
        )

        self.assertTrue(password.isdigit())


    def test_symbols_only(self):

        password = generate_password(
            16, False, False, False, True
        )

        self.assertTrue(
            all(c in string.punctuation for c in password)
        )


    def test_all_character_types(self):

        password = generate_password()

        self.assertTrue(any(c.isupper() for c in password))
        self.assertTrue(any(c.islower() for c in password))
        self.assertTrue(any(c.isdigit() for c in password))

        self.assertTrue(
            any(c in string.punctuation for c in password)
        )


    def test_multiple_passwords(self):

        passwords = generate_multiple_passwords(
            count=5,
            length=16
        )

        self.assertEqual(len(passwords), 5)

        self.assertTrue(
            all(len(p) == 16 for p in passwords)
        )


    def test_invalid_length(self):

        with self.assertRaises(ValueError):

            generate_password(length=3)


    def test_no_character_selection(self):

        with self.assertRaises(ValueError):

            generate_password(
                16, False, False, False, False
            )


    def test_invalid_password_count(self):

        with self.assertRaises(ValueError):

            generate_multiple_passwords(count=25)


if __name__ == "__main__":

    unittest.main()
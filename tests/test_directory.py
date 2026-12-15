import unittest
from scripts.directory import render, update, START, END


class DirectoryTests(unittest.TestCase):
    entry = dict(name='Study', description='A sample.', status='Design', repo=None)

    def test_no_invented_link(self):
        self.assertNotIn('https:', render([self.entry]))

    def test_bad_data(self):
        for patch in [dict(status='Available'), dict(repo='unreviewed'), dict(name='name|field'),
                      dict(description='[test](https://example.org)'), dict(status='Shipped')]:
            with self.subTest(patch=patch), self.assertRaises(ValueError):
                render([{**self.entry, **patch}])
        with self.assertRaises(ValueError):
            render([self.entry, self.entry])

    def test_idempotent_and_bounded(self):
        doc = 'before'+START+END+'after'
        once = update(doc, [self.entry])
        self.assertEqual(update(once, [self.entry]), once)
        self.assertTrue(once.startswith('before') and once.endswith('after'))
        with self.assertRaises(ValueError):
            update(doc+END, [self.entry])

# Copyright 2020 Google LLC
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     https://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

# Lint as: python3
"""
Unit tests for make_corpus_dir.py
"""

import os
import tempfile
import unittest
from fuzzing.tools.make_corpus_dir import expand_corpus_to_file_list


def write_file(path):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as corpus_file:
        corpus_file.write("test")


class ExpandCorpusToFileListTest(unittest.TestCase):

    def test_single_file(self):
        with tempfile.TemporaryDirectory() as root:
            corpus = os.path.join(root, "entry")
            write_file(corpus)
            file_list = []
            expand_corpus_to_file_list(corpus, file_list)
            self.assertCountEqual([corpus], file_list)

    def test_directory(self):
        with tempfile.TemporaryDirectory() as root:
            entries = [
                os.path.join(root, "entry"),
                os.path.join(root, "nested", "entry"),
            ]
            for entry in entries:
                write_file(entry)
            file_list = []
            expand_corpus_to_file_list(root, file_list)
            self.assertCountEqual(entries, file_list)

    def test_hidden_entries(self):
        with tempfile.TemporaryDirectory() as root:
            entries = [
                os.path.join(root, ".entry"),
                os.path.join(root, ".nested", "entry"),
            ]
            for entry in entries:
                write_file(entry)
            file_list = []
            expand_corpus_to_file_list(root, file_list)
            self.assertCountEqual(entries, file_list)


if __name__ == '__main__':
    unittest.main()

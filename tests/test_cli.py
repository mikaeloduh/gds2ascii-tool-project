import unittest
import struct
import json
import os
import tempfile

from gds2ascii import convert


class TestCLI(unittest.TestCase):

    def test_convert_returns_data_and_writes_json(self):
        # Build a minimal GDSII stream with two records:
        # HEADER declares the GDSII version, and ENDLIB terminates the library.
        input_data = b''.join([
            # HEADER record: length=6, record type=0x00, data type=0x02 (2-byte int)
            struct.pack('>hbb', 6, 0x00, 0x02),
            # HEADER payload: version number 7
            struct.pack('>h', 7),
            # ENDLIB record: length=4, record type=0x04, data type=0x00 (no data)
            struct.pack('>hbb', 4, 0x04, 0x00),
        ])
        expected = [['HEADER', [7]], ['ENDLIB', []]]

        with tempfile.TemporaryDirectory() as tmpdir:
            input_path = os.path.join(tmpdir, 'input.gds')
            output_path = os.path.join(tmpdir, 'output.json')

            with open(input_path, 'wb') as ifile:
                ifile.write(input_data)

            result = convert(input_path, output_path)

            # convert() should return the parsed records and write the same data as JSON.
            self.assertEqual(result, expected)
            self.assertTrue(os.path.exists(output_path))

            with open(output_path) as ofile:
                self.assertEqual(json.load(ofile), expected)


if __name__ == '__main__':
    unittest.main()

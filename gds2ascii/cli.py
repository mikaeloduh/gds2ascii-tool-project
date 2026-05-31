import argparse

from gds2ascii.core import convert

def main():
    parser = argparse.ArgumentParser(description='Convert GDSII file to ASCII format.')
    parser.add_argument('input_file', help='Input GDSII file path')
    parser.add_argument('output_file', help='Output JSON file path')
    args = parser.parse_args()

    convert(args.input_file, args.output_file, print_records=True)

if __name__ == '__main__':
    main()

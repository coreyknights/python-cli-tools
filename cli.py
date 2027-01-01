import argparse

parser = argparse.ArgumentParser(description='Demo CLI')
parser.add_argument('--name', default='World')
args = parser.parse_args()
print(f'Hello, {args.name}!')


import click
from .core.generators import fibonacci_generator

@click.command()
@click.option('--count', default=5)
def main(count):
    gen = fibonacci_generator()
    for _ in range(count):
        print(next(gen))

if __name__ == '__main__':
    main()

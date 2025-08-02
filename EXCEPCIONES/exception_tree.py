def print_exceptions_hierarchy(exception_Class, indent=0):
    print(' ' * indent + exception_Class.__name__)
    for subclass in exception_Class.__subclasses__():
        print_exceptions_hierarchy(subclass, indent + 4)

print_exceptions_hierarchy(Exception)
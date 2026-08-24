def greet():
    return "Welcome to the DevOps Documentation Project"


def show_status():
    print("Project status: Active")


def main():
    print(greet())
    show_status()
    print("Documentation is generated using Git history.")


if __name__ == "__main__":
    main()

class Mock:
    def __init__(self, **kargs):
        for k, v in kargs.items():
            setattr(self, k, v)

    def __str__(self) -> str:
        return f"{self}"


class Mocker(Mock):
    def __init__(self, **kargs):
        super().__init__(**kargs)
        self.post = kargs.pop("post", ["user", "memo"])
        self.routes = {"get": ["data", "healty"], "post": self.post}

    def get_values(self):
        self.routes.update({"put": ["None", "default"]})
        self.routes.update({"delete": ["None", "default"]})

        values = {"main": self.routes}
        return values


def main():
    m = Mocker()
    values = m.get_values()
    pairs = [(key, value) for _, vs in values.items() for key, value in vs.items()]
    print("\n".join(f"{key}, {value}" for key, value in pairs))


if __name__ == "__main__":
    main()

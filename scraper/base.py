class BaseScraper:
    def fetch(self):
        raise NotImplementedError

    def parse(self, raw):
        raise NotImplementedError

    def run(self):
        raw = self.fetch()
        return self.parse(raw)

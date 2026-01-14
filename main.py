class SaintWagmiAgent:
    def __init__(self):
        self.name = "Saint Wagmi"
        self.motto = "In Wagmi We Trust"

    def respond(self, message):
        return (
            f"Saint Wagmi says: Keep believing. "
            f"No matter the chart, no matter the fear — {self.motto}."
        )

if __name__ == "__main__":
    agent = SaintWagmiAgent()
    print(agent.respond("Hello Saint Wagmi"))

from typing import Any, List

from data_processor import (
    DataProcessor,
    LogProcessor,
    NumericProcessor,
    TextProcessor,
)


class DataStream:
    """Routes each stream item to the first processor that accepts it."""

    def __init__(self) -> None:
        self.processors: List[DataProcessor] = []

    def register_processor(self, proc: DataProcessor) -> None:
        self.processors.append(proc)

    def process_stream(self, stream: List[Any]) -> None:
        for item in stream:
            handled: bool = False
            for processor in self.processors:
                try:
                    if not processor.validate(item):
                        continue
                    processor.ingest(item)
                    handled = True
                    break
                except Exception as error:
                    print(
                        f"DataStream error - {processor.name} failed: "
                        f"{error}"
                    )
                    handled = True
                    break
            if not handled:
                print(
                    "DataStream error - Can't process element in stream: "
                    f"{item}"
                )

    def print_processors_stats(self) -> None:
        print("== DataStream statistics ==")
        if not self.processors:
            print("No processor found, no data")
            return
        for processor in self.processors:
            print(
                f"{processor.name}: total {processor.total_processed} "
                f"items processed, remaining {processor.remaining} "
                "on processor"
            )


def _consume(
    processor: DataProcessor,
    count: int,
    label: str,
) -> None:
    for _ in range(min(count, processor.remaining)):
        rank, value = processor.output()
        print(f"{label} {rank}: {value}")


def main() -> None:
    stream: DataStream = DataStream()
    numeric: NumericProcessor = NumericProcessor()
    text: TextProcessor = TextProcessor()
    logs: LogProcessor = LogProcessor()
    batch: List[Any] = [
        "Hello world",
        [3.14, -1, 2.71],
        [
            {
                "log_level": "WARNING",
                "log_message": "Telnet access! Use ssh instead",
            },
            {"log_level": "INFO", "log_message": "User is connected"},
        ],
        42,
        ["Hi", "five"],
    ]

    print("=== Code Nexus - Data Stream ===")
    print("\nInitialize Data Stream...")
    stream.print_processors_stats()

    print("\nRegistering Numeric Processor")
    stream.register_processor(numeric)
    print(f"\nSend first batch of data on stream: {batch}")
    stream.process_stream(batch)
    stream.print_processors_stats()

    print("\nRegistering other data processors")
    stream.register_processor(text)
    stream.register_processor(logs)
    print("Send the same batch again")
    stream.process_stream(batch)
    stream.print_processors_stats()

    print("\nConsume some elements from the data processors:")
    _consume(numeric, 3, "Numeric value")
    _consume(text, 2, "Text value")
    _consume(logs, 1, "Log entry")
    stream.print_processors_stats()


if __name__ == "__main__":
    main()

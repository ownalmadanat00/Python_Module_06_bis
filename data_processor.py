from abc import ABC, abstractmethod
from typing import Any, Dict, List, Tuple, Union


NumericValue = Union[int, float]
NumericInput = Union[NumericValue, List[NumericValue]]
TextInput = Union[str, List[str]]
LogEntry = Dict[str, str]
LogInput = Union[LogEntry, List[LogEntry]]


class DataProcessor(ABC):
    """Common interface and output queue for every data processor."""

    def __init__(self, name: str) -> None:
        self.name: str = name
        self.total_processed: int = 0
        self._queue: List[Tuple[int, str]] = []

    @abstractmethod
    def validate(self, data: Any) -> bool:
        """Return whether this processor accepts the provided data."""
        raise NotImplementedError

    @abstractmethod
    def ingest(self, data: Any) -> None:
        """Convert accepted input into queued strings."""
        raise NotImplementedError

    def output(self) -> Tuple[int, str]:
        """Remove and return the oldest processed item and its rank."""
        if not self._queue:
            raise IndexError("No processed data is available.")
        return self._queue.pop(0)

    @property
    def remaining(self) -> int:
        """Return the number of queued items waiting to be consumed."""
        return len(self._queue)

    def _store(self, value: str) -> None:
        """Queue one string and assign its zero-based processing rank."""
        self._queue.append((self.total_processed, value))
        self.total_processed += 1


class NumericProcessor(DataProcessor):
    def __init__(self) -> None:
        super().__init__("Numeric Processor")

    def validate(self, data: Any) -> bool:
        if isinstance(data, (int, float)) and not isinstance(data, bool):
            return True
        if isinstance(data, list):
            return all(
                isinstance(item, (int, float))
                and not isinstance(item, bool)
                for item in data
            )
        return False

    def ingest(self, data: NumericInput) -> None:
        if not self.validate(data):
            raise ValueError("Improper numeric data")
        if isinstance(data, list):
            for item in data:
                self._store(str(item))
        else:
            self._store(str(data))


class TextProcessor(DataProcessor):
    def __init__(self) -> None:
        super().__init__("Text Processor")

    def validate(self, data: Any) -> bool:
        if isinstance(data, str):
            return True
        if isinstance(data, list):
            return all(isinstance(item, str) for item in data)
        return False

    def ingest(self, data: TextInput) -> None:
        if not self.validate(data):
            raise ValueError("Improper text data")
        if isinstance(data, list):
            for item in data:
                self._store(item)
        else:
            self._store(data)


class LogProcessor(DataProcessor):
    def __init__(self) -> None:
        super().__init__("Log Processor")

    def _is_log_entry(self, data: Any) -> bool:
        return (
            isinstance(data, dict)
            and all(isinstance(key, str) for key in data)
            and all(isinstance(value, str) for value in data.values())
        )

    def validate(self, data: Any) -> bool:
        if self._is_log_entry(data):
            return True
        if isinstance(data, list):
            return all(self._is_log_entry(item) for item in data)
        return False

    def _format_entry(self, entry: LogEntry) -> str:
        level: str = entry.get("log_level", "")
        message: str = entry.get("log_message", "")
        if "log_level" in entry and "log_message" in entry:
            return f"{level}: {message}"
        return ", ".join(
            f"{key}: {value}" for key, value in entry.items()
        )

    def ingest(self, data: LogInput) -> None:
        if not self.validate(data):
            raise ValueError("Improper log data")
        entries: List[LogEntry]
        if isinstance(data, list):
            entries = data
        else:
            entries = [data]
        for entry in entries:
            self._store(self._format_entry(entry))


def _drain(processor: DataProcessor, count: int, label: str) -> None:
    for index in range(min(count, processor.remaining)):
        rank, value = processor.output()
        print(f"{label} {rank}: {value}")


def main() -> None:
    numeric: NumericProcessor = NumericProcessor()
    text: TextProcessor = TextProcessor()
    logs: LogProcessor = LogProcessor()

    print("=== Code Nexus - Data Processor ===")

    print("\nTesting Numeric Processor...")
    print(f"Trying to validate input '42': {numeric.validate(42)}")
    print(
        "Trying to validate input 'Hello': "
        f"{numeric.validate('Hello')}"
    )
    print("Test invalid ingestion of string 'foo' without prior validation:")
    try:
        # Intentional type warning: test the runtime guard directly.
        numeric.ingest("foo")
    except ValueError as error:
        print(f"Got exception: {error}")
    numeric.ingest([1, 2, 3, 4, 5])
    print("Processing data: [1, 2, 3, 4, 5]")
    print("Extracting 3 values...")
    _drain(numeric, 3, "Numeric value")

    print("\nTesting Text Processor...")
    print(f"Trying to validate input '42': {text.validate(42)}")
    text.ingest(["Hello", "Nexus", "World"])
    print("Processing data: ['Hello', 'Nexus', 'World']")
    print("Extracting 1 value...")
    _drain(text, 1, "Text value")

    print("\nTesting Log Processor...")
    print(f"Trying to validate input 'Hello': {logs.validate('Hello')}")
    entries: List[LogEntry] = [
        {"log_level": "NOTICE", "log_message": "Connection to server"},
        {"log_level": "ERROR", "log_message": "Unauthorized access!!"},
    ]
    logs.ingest(entries)
    print(f"Processing data: {entries}")
    print("Extracting 2 values...")
    _drain(logs, 2, "Log entry")


if __name__ == "__main__":
    main()

from typing import Any, List, Protocol, Tuple

from data_processor import (
    LogProcessor,
    NumericProcessor,
    TextProcessor,
)
from data_stream import DataStream


class ExportPlugin(Protocol):
    def process_output(self, data: List[Tuple[int, str]]) -> None:
        ...


class CSVExportPlugin:
    def _escape_field(self, value: str) -> str:
        if any(char in value for char in [",", '"', "\n", "\r"]):
            return '"' + value.replace('"', '""') + '"'
        return value

    def process_output(self, data: List[Tuple[int, str]]) -> None:
        row: str = ",".join(
            self._escape_field(value) for _, value in data
        )
        print("CSV Output:")
        print(row)


class JSONExportPlugin:
    def _escape_string(self, value: str) -> str:
        escapes: dict[str, str] = {
            '"': '\\"',
            "\\": "\\\\",
            "\b": "\\b",
            "\f": "\\f",
            "\n": "\\n",
            "\r": "\\r",
            "\t": "\\t",
        }
        escaped: List[str] = []
        for char in value:
            if char in escapes:
                escaped.append(escapes[char])
            elif ord(char) < 32:
                escaped.append(f"\\u{ord(char):04x}")
            else:
                escaped.append(char)
        return "".join(escaped)

    def process_output(self, data: List[Tuple[int, str]]) -> None:
        fields: List[str] = []
        for rank, value in data:
            fields.append(
                f'"item_{rank}": "{self._escape_string(value)}"'
            )
        print("JSON Output:")
        print("{" + ", ".join(fields) + "}")


class DataPipeline(DataStream):
    def output_pipeline(
        self,
        nb: int,
        plugin: ExportPlugin,
    ) -> None:
        if nb <= 0:
            return
        for processor in self.processors:
            output: List[Tuple[int, str]] = []
            for _ in range(min(nb, processor.remaining)):
                output.append(processor.output())
            if output:
                plugin.process_output(output)


def _make_batch() -> List[Any]:
    return [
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


def main() -> None:
    pipeline: DataPipeline = DataPipeline()
    pipeline.register_processor(NumericProcessor())
    pipeline.register_processor(TextProcessor())
    pipeline.register_processor(LogProcessor())
    csv_plugin: CSVExportPlugin = CSVExportPlugin()
    json_plugin: JSONExportPlugin = JSONExportPlugin()

    print("=== Code Nexus - Data Pipeline ===")
    print("\nInitialize Data Stream...")
    pipeline.print_processors_stats()

    print("\nRegistering Processors")
    first_batch: List[Any] = _make_batch()
    print(f"\nSend first batch of data on stream: {first_batch}")
    pipeline.process_stream(first_batch)
    pipeline.print_processors_stats()

    print("\nSend 3 processed data from each processor to a CSV plugin:")
    pipeline.output_pipeline(3, csv_plugin)
    pipeline.print_processors_stats()

    second_batch: List[Any] = [
        21,
        ["I love AI", "LLMs are wonderful", "Stay healthy"],
        [
            {"log_level": "ERROR", "log_message": "500 server crash"},
            {
                "log_level": "NOTICE",
                "log_message": "Certificate expires in 10 days",
            },
        ],
        [32, 42, 64, 84, 128, 168],
        "World hello",
    ]
    print(f"\nSend another batch of data: {second_batch}")
    pipeline.process_stream(second_batch)
    pipeline.print_processors_stats()

    print("\nSend 5 processed data from each processor to a JSON plugin:")
    pipeline.output_pipeline(5, json_plugin)
    pipeline.print_processors_stats()


if __name__ == "__main__":
    main()

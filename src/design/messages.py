import enum
from dataclasses import dataclass
from typing import Protocol


class MessageType(enum.Enum):
    TELEGRAM = enum.auto()
    MATTERMOST = enum.auto()
    SLACK = enum.auto()


@dataclass
class JsonMessage:
    message_type: MessageType
    payload: dict


@dataclass
class ParsedMessage:
    """There is no need to describe anything here."""
    source: str
    message_id: int
    author: str
    text: str

class MessageParser(Protocol):
    def parse(self, message: JsonMessage) -> ParsedMessage:
        ...

class TelegramMessageParser(MessageParser):
    def parse(self, message: JsonMessage) -> ParsedMessage:
        ...

class MattermostMessageParser(MessageParser):
    def parse(self, message: JsonMessage) -> ParsedMessage:
        ...

class SlackMessageParser(MessageParser):
    def parse(self, message: JsonMessage) -> ParsedMessage:
        ...
    
class ParserFactory:
    def choose_parser(self, message_type: MessageType) -> MessageParser:
        if message_type == MessageType.TELEGRAM:
            return TelegramMessageParser()
        if message_type == MessageType.MATTERMOST:
            return MattermostMessageParser()
        if message_type == MessageType.SLACK:
            return SlackMessageParser()
        raise ValueError("Unsupported message type")
            

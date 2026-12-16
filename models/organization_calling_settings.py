from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

@dataclass
class OrganizationCallingSettings(AdditionalDataHolder, Parsable):
    """
    Organization preferences for call recording, transcription and AI summaries.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # Generating AI summaries of completed calls.
    ai_summarization: Optional[bool] = None
    # Recording calls for playback.
    call_recording: Optional[bool] = None
    # Transcribing calls live and retaining the transcript after hangup.
    call_transcription: Optional[bool] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> OrganizationCallingSettings:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: OrganizationCallingSettings
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return OrganizationCallingSettings()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        fields: dict[str, Callable[[Any], None]] = {
            "aiSummarization": lambda n : setattr(self, 'ai_summarization', n.get_bool_value()),
            "callRecording": lambda n : setattr(self, 'call_recording', n.get_bool_value()),
            "callTranscription": lambda n : setattr(self, 'call_transcription', n.get_bool_value()),
        }
        return fields
    
    def serialize(self,writer: SerializationWriter) -> None:
        """
        Serializes information the current object
        param writer: Serialization writer to use to serialize this model
        Returns: None
        """
        if writer is None:
            raise TypeError("writer cannot be null.")
        writer.write_bool_value("aiSummarization", self.ai_summarization)
        writer.write_bool_value("callRecording", self.call_recording)
        writer.write_bool_value("callTranscription", self.call_transcription)
        writer.write_additional_data_value(self.additional_data)
    


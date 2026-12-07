from __future__ import annotations
import datetime
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .outbound_phone_number_capacity_sms_ramp_direction import OutboundPhoneNumberCapacity_smsRampDirection
    from .outbound_phone_number_capacity_voice_ramp_direction import OutboundPhoneNumberCapacity_voiceRampDirection
    from .phone_number_outbound_health_status import PhoneNumberOutboundHealthStatus

@dataclass
class OutboundPhoneNumberCapacity(AdditionalDataHolder, Parsable):
    """
    Reports the sending capacity, current load, and availability of a phone number considered for outbound delivery.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # Time at which the sender's usage and next slots were evaluated.
    calculated_at: Optional[datetime.datetime] = None
    # Indicates whether Leadping successfully calculated capacity for this phone number.
    capacity_available: Optional[bool] = None
    # Human-readable reason for the current phone-number health state.
    health_reason: Optional[str] = None
    # Defines phone-number outbound health states used by pacing.
    health_status: Optional[PhoneNumberOutboundHealthStatus] = None
    # Next time an active reservation starts or expires and may change the reported usage.
    next_reservation_change_at: Optional[datetime.datetime] = None
    # Phone number associated with this Leadping outbound phone number capacity.
    phone_number: Optional[str] = None
    # Unique identifier of the phone number associated with this Leadping outbound phone number capacity.
    phone_number_id: Optional[str] = None
    # Indicates whether this phone number has an approved 10DLC messaging campaign assignment.
    sms_approved: Optional[bool] = None
    # Next time an attempt leaves the rolling 24-hour SMS window.
    sms_daily_resets_at: Optional[datetime.datetime] = None
    # Next time an attempt leaves the rolling 60-minute SMS window.
    sms_hourly_resets_at: Optional[datetime.datetime] = None
    # Number of SMS limit this hour represented by this Leadping outbound phone number capacity.
    sms_limit_this_hour: Optional[int] = None
    # SMS limit for one rolling minute.
    sms_limit_this_minute: Optional[int] = None
    # Number of SMS limit today represented by this Leadping outbound phone number capacity.
    sms_limit_today: Optional[int] = None
    # The next time SMS capacity becomes available in the rolling minute window.
    sms_minutely_resets_at: Optional[datetime.datetime] = None
    # Earliest projected automated SMS slot under the current sender limits and spacing. Null when unavailable.
    sms_next_slot_at: Optional[datetime.datetime] = None
    # Indicates whether a phone number's channel capacity is increasing, decreasing, or stable.
    sms_ramp_direction: Optional[OutboundPhoneNumberCapacity_smsRampDirection] = None
    # Indicates whether SMS limits for this phone number are still ramping up.
    sms_ramping: Optional[bool] = None
    # SMS remaining this hour for the applicable messaging or voice capacity window.
    sms_remaining_this_hour: Optional[int] = None
    # SMS remaining in the current rolling minute.
    sms_remaining_this_minute: Optional[int] = None
    # SMS remaining today for the applicable messaging or voice capacity window.
    sms_remaining_today: Optional[int] = None
    # SMS used this hour for the applicable messaging or voice capacity window.
    sms_used_this_hour: Optional[int] = None
    # SMS used in the current rolling minute.
    sms_used_this_minute: Optional[int] = None
    # SMS used today for the applicable messaging or voice capacity window.
    sms_used_today: Optional[int] = None
    # Next time an attempt leaves the rolling 24-hour voice window.
    voice_daily_resets_at: Optional[datetime.datetime] = None
    # Next time an attempt leaves the rolling 60-minute voice window.
    voice_hourly_resets_at: Optional[datetime.datetime] = None
    # Voice limit this hour associated with this Leadping outbound phone number capacity.
    voice_limit_this_hour: Optional[int] = None
    # Voice limit for one rolling minute.
    voice_limit_this_minute: Optional[int] = None
    # Voice limit today associated with this Leadping outbound phone number capacity.
    voice_limit_today: Optional[int] = None
    # The next time voice capacity becomes available in the rolling minute window.
    voice_minutely_resets_at: Optional[datetime.datetime] = None
    # Earliest projected call slot under the current sender limits and spacing. Null when unavailable.
    voice_next_slot_at: Optional[datetime.datetime] = None
    # Indicates whether a phone number's channel capacity is increasing, decreasing, or stable.
    voice_ramp_direction: Optional[OutboundPhoneNumberCapacity_voiceRampDirection] = None
    # Indicates whether call limits for this phone number are still ramping up.
    voice_ramping: Optional[bool] = None
    # Voice remaining this hour for the applicable messaging or voice capacity window.
    voice_remaining_this_hour: Optional[int] = None
    # Voice remaining in the current rolling minute.
    voice_remaining_this_minute: Optional[int] = None
    # Voice remaining today for the applicable messaging or voice capacity window.
    voice_remaining_today: Optional[int] = None
    # Voice used this hour for the applicable messaging or voice capacity window.
    voice_used_this_hour: Optional[int] = None
    # Voice used in the current rolling minute.
    voice_used_this_minute: Optional[int] = None
    # Voice used today for the applicable messaging or voice capacity window.
    voice_used_today: Optional[int] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> OutboundPhoneNumberCapacity:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: OutboundPhoneNumberCapacity
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return OutboundPhoneNumberCapacity()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .outbound_phone_number_capacity_sms_ramp_direction import OutboundPhoneNumberCapacity_smsRampDirection
        from .outbound_phone_number_capacity_voice_ramp_direction import OutboundPhoneNumberCapacity_voiceRampDirection
        from .phone_number_outbound_health_status import PhoneNumberOutboundHealthStatus

        from .outbound_phone_number_capacity_sms_ramp_direction import OutboundPhoneNumberCapacity_smsRampDirection
        from .outbound_phone_number_capacity_voice_ramp_direction import OutboundPhoneNumberCapacity_voiceRampDirection
        from .phone_number_outbound_health_status import PhoneNumberOutboundHealthStatus

        fields: dict[str, Callable[[Any], None]] = {
            "calculatedAt": lambda n : setattr(self, 'calculated_at', n.get_datetime_value()),
            "capacityAvailable": lambda n : setattr(self, 'capacity_available', n.get_bool_value()),
            "healthReason": lambda n : setattr(self, 'health_reason', n.get_str_value()),
            "healthStatus": lambda n : setattr(self, 'health_status', n.get_enum_value(PhoneNumberOutboundHealthStatus)),
            "nextReservationChangeAt": lambda n : setattr(self, 'next_reservation_change_at', n.get_datetime_value()),
            "phoneNumber": lambda n : setattr(self, 'phone_number', n.get_str_value()),
            "phoneNumberId": lambda n : setattr(self, 'phone_number_id', n.get_str_value()),
            "smsApproved": lambda n : setattr(self, 'sms_approved', n.get_bool_value()),
            "smsDailyResetsAt": lambda n : setattr(self, 'sms_daily_resets_at', n.get_datetime_value()),
            "smsHourlyResetsAt": lambda n : setattr(self, 'sms_hourly_resets_at', n.get_datetime_value()),
            "smsLimitThisHour": lambda n : setattr(self, 'sms_limit_this_hour', n.get_int_value()),
            "smsLimitThisMinute": lambda n : setattr(self, 'sms_limit_this_minute', n.get_int_value()),
            "smsLimitToday": lambda n : setattr(self, 'sms_limit_today', n.get_int_value()),
            "smsMinutelyResetsAt": lambda n : setattr(self, 'sms_minutely_resets_at', n.get_datetime_value()),
            "smsNextSlotAt": lambda n : setattr(self, 'sms_next_slot_at', n.get_datetime_value()),
            "smsRampDirection": lambda n : setattr(self, 'sms_ramp_direction', n.get_enum_value(OutboundPhoneNumberCapacity_smsRampDirection)),
            "smsRamping": lambda n : setattr(self, 'sms_ramping', n.get_bool_value()),
            "smsRemainingThisHour": lambda n : setattr(self, 'sms_remaining_this_hour', n.get_int_value()),
            "smsRemainingThisMinute": lambda n : setattr(self, 'sms_remaining_this_minute', n.get_int_value()),
            "smsRemainingToday": lambda n : setattr(self, 'sms_remaining_today', n.get_int_value()),
            "smsUsedThisHour": lambda n : setattr(self, 'sms_used_this_hour', n.get_int_value()),
            "smsUsedThisMinute": lambda n : setattr(self, 'sms_used_this_minute', n.get_int_value()),
            "smsUsedToday": lambda n : setattr(self, 'sms_used_today', n.get_int_value()),
            "voiceDailyResetsAt": lambda n : setattr(self, 'voice_daily_resets_at', n.get_datetime_value()),
            "voiceHourlyResetsAt": lambda n : setattr(self, 'voice_hourly_resets_at', n.get_datetime_value()),
            "voiceLimitThisHour": lambda n : setattr(self, 'voice_limit_this_hour', n.get_int_value()),
            "voiceLimitThisMinute": lambda n : setattr(self, 'voice_limit_this_minute', n.get_int_value()),
            "voiceLimitToday": lambda n : setattr(self, 'voice_limit_today', n.get_int_value()),
            "voiceMinutelyResetsAt": lambda n : setattr(self, 'voice_minutely_resets_at', n.get_datetime_value()),
            "voiceNextSlotAt": lambda n : setattr(self, 'voice_next_slot_at', n.get_datetime_value()),
            "voiceRampDirection": lambda n : setattr(self, 'voice_ramp_direction', n.get_enum_value(OutboundPhoneNumberCapacity_voiceRampDirection)),
            "voiceRamping": lambda n : setattr(self, 'voice_ramping', n.get_bool_value()),
            "voiceRemainingThisHour": lambda n : setattr(self, 'voice_remaining_this_hour', n.get_int_value()),
            "voiceRemainingThisMinute": lambda n : setattr(self, 'voice_remaining_this_minute', n.get_int_value()),
            "voiceRemainingToday": lambda n : setattr(self, 'voice_remaining_today', n.get_int_value()),
            "voiceUsedThisHour": lambda n : setattr(self, 'voice_used_this_hour', n.get_int_value()),
            "voiceUsedThisMinute": lambda n : setattr(self, 'voice_used_this_minute', n.get_int_value()),
            "voiceUsedToday": lambda n : setattr(self, 'voice_used_today', n.get_int_value()),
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
        writer.write_datetime_value("calculatedAt", self.calculated_at)
        writer.write_bool_value("capacityAvailable", self.capacity_available)
        writer.write_str_value("healthReason", self.health_reason)
        writer.write_enum_value("healthStatus", self.health_status)
        writer.write_datetime_value("nextReservationChangeAt", self.next_reservation_change_at)
        writer.write_str_value("phoneNumber", self.phone_number)
        writer.write_str_value("phoneNumberId", self.phone_number_id)
        writer.write_bool_value("smsApproved", self.sms_approved)
        writer.write_datetime_value("smsDailyResetsAt", self.sms_daily_resets_at)
        writer.write_datetime_value("smsHourlyResetsAt", self.sms_hourly_resets_at)
        writer.write_int_value("smsLimitThisHour", self.sms_limit_this_hour)
        writer.write_int_value("smsLimitThisMinute", self.sms_limit_this_minute)
        writer.write_int_value("smsLimitToday", self.sms_limit_today)
        writer.write_datetime_value("smsMinutelyResetsAt", self.sms_minutely_resets_at)
        writer.write_datetime_value("smsNextSlotAt", self.sms_next_slot_at)
        writer.write_enum_value("smsRampDirection", self.sms_ramp_direction)
        writer.write_bool_value("smsRamping", self.sms_ramping)
        writer.write_int_value("smsRemainingThisHour", self.sms_remaining_this_hour)
        writer.write_int_value("smsRemainingThisMinute", self.sms_remaining_this_minute)
        writer.write_int_value("smsRemainingToday", self.sms_remaining_today)
        writer.write_int_value("smsUsedThisHour", self.sms_used_this_hour)
        writer.write_int_value("smsUsedThisMinute", self.sms_used_this_minute)
        writer.write_int_value("smsUsedToday", self.sms_used_today)
        writer.write_datetime_value("voiceDailyResetsAt", self.voice_daily_resets_at)
        writer.write_datetime_value("voiceHourlyResetsAt", self.voice_hourly_resets_at)
        writer.write_int_value("voiceLimitThisHour", self.voice_limit_this_hour)
        writer.write_int_value("voiceLimitThisMinute", self.voice_limit_this_minute)
        writer.write_int_value("voiceLimitToday", self.voice_limit_today)
        writer.write_datetime_value("voiceMinutelyResetsAt", self.voice_minutely_resets_at)
        writer.write_datetime_value("voiceNextSlotAt", self.voice_next_slot_at)
        writer.write_enum_value("voiceRampDirection", self.voice_ramp_direction)
        writer.write_bool_value("voiceRamping", self.voice_ramping)
        writer.write_int_value("voiceRemainingThisHour", self.voice_remaining_this_hour)
        writer.write_int_value("voiceRemainingThisMinute", self.voice_remaining_this_minute)
        writer.write_int_value("voiceRemainingToday", self.voice_remaining_today)
        writer.write_int_value("voiceUsedThisHour", self.voice_used_this_hour)
        writer.write_int_value("voiceUsedThisMinute", self.voice_used_this_minute)
        writer.write_int_value("voiceUsedToday", self.voice_used_today)
        writer.write_additional_data_value(self.additional_data)
    


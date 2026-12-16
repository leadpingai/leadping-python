from enum import Enum

class ConsentVerificationStatus(str, Enum):
    Verified = "Verified",
    SourceAttested = "SourceAttested",
    Unverified = "Unverified",
    Quarantined = "Quarantined",


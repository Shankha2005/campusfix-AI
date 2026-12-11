from app.common.constants import HostelGenderType


HOSTEL_SEED_DATA = [
    {
        "name": "CV Raman / Shibiravan Hostel",
        "gender_type": HostelGenderType.BOYS,
        "description": "Boys hostel for student accommodation.",
        "blocks": [],
    },
    {
        "name": "Aryabhatta Hostel",
        "gender_type": HostelGenderType.MIXED,
        "description": "Hostel with multiple blocks including a girls-only block.",
        "blocks": [
            {
                "block_name": "Block A",
                "gender_type": HostelGenderType.BOYS,
                "floors": 4,
            },
            {
                "block_name": "Block B",
                "gender_type": HostelGenderType.BOYS,
                "floors": 4,
            },
            {
                "block_name": "Block C",
                "gender_type": HostelGenderType.GIRLS,
                "floors": 4,
            },
            {
                "block_name": "Block D",
                "gender_type": HostelGenderType.BOYS,
                "floors": 4,
            },
        ],
    },
    {
        "name": "Kalam Hostel",
        "gender_type": HostelGenderType.BOYS,
        "description": "Boys hostel with four blocks.",
        "blocks": [
            {
                "block_name": "Block A",
                "gender_type": HostelGenderType.BOYS,
                "floors": 4,
            },
            {
                "block_name": "Block B",
                "gender_type": HostelGenderType.BOYS,
                "floors": 4,
            },
            {
                "block_name": "Block C",
                "gender_type": HostelGenderType.BOYS,
                "floors": 4,
            },
            {
                "block_name": "Block D",
                "gender_type": HostelGenderType.BOYS,
                "floors": 4,
            },
        ],
    },
    {
        "name": "Asima Girls Hostel",
        "gender_type": HostelGenderType.GIRLS,
        "description": "Girls-only hostel.",
        "blocks": [],
    },
]
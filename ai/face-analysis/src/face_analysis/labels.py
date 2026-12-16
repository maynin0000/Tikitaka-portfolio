"""Canonical labels for the approved celebrity reference dataset.

``analysis_group`` selects a user-requested result space. It must never be
inferred from a face image.
"""

from __future__ import annotations

from dataclasses import dataclass


FACE_TYPE_KO = {
    "dog": "강아지상",
    "cat": "고양이상",
    "rabbit": "토끼상",
    "fox": "여우상",
    "deer": "사슴상",
    "turtle": "꼬북이상",
    "hamster": "햄스터상",
    "snake": "뱀상",
    "dinosaur": "공룡상",
    "wolf": "늑대상",
}

ANALYSIS_GROUP_LABELS = {
    "female": (
        "dog",
        "cat",
        "rabbit",
        "fox",
        "deer",
        "turtle",
        "hamster",
        "snake",
        "dinosaur",
    ),
    "male": (
        "dog",
        "cat",
        "rabbit",
        "fox",
        "deer",
        "snake",
        "dinosaur",
        "wolf",
    ),
}


@dataclass(frozen=True)
class ReferencePerson:
    file_prefix: str
    person_id: str
    display_name: str
    analysis_group: str
    face_type: str


def _person(
    file_prefix: str,
    person_id: str,
    display_name: str,
    analysis_group: str,
    face_type: str,
) -> ReferencePerson:
    return ReferencePerson(
        file_prefix, person_id, display_name, analysis_group, face_type
    )


REFERENCE_PEOPLE = (
    _person("ref01", "reference_01", "참조 인물 01", "female", "dog"),
    _person("ref02", "reference_02", "참조 인물 02", "female", "dog"),
    _person("ref03", "reference_03", "참조 인물 03", "female", "dog"),
    _person("ref04", "reference_04", "참조 인물 04", "female", "dog"),
    _person("ref05", "reference_05", "참조 인물 05", "male", "dog"),
    _person("ref06", "reference_06", "참조 인물 06", "male", "dog"),
    _person("ref07", "reference_07", "참조 인물 07", "male", "dog"),
    _person("ref08", "reference_08", "참조 인물 08", "male", "dog"),
    _person("ref09", "reference_09", "참조 인물 09", "female", "cat"),
    _person("ref10", "reference_10", "참조 인물 10", "female", "cat"),
    _person("ref11", "reference_11", "참조 인물 11", "female", "cat"),
    _person("ref12", "reference_12", "참조 인물 12", "female", "cat"),
    _person("ref13", "reference_13", "참조 인물 13", "male", "cat"),
    _person("ref14", "reference_14", "참조 인물 14", "male", "cat"),
    _person("ref15", "reference_15", "참조 인물 15", "male", "cat"),
    _person("ref16", "reference_16", "참조 인물 16", "male", "cat"),
    _person("ref17", "reference_17", "참조 인물 17", "female", "rabbit"),
    _person("ref18", "reference_18", "참조 인물 18", "female", "rabbit"),
    _person("ref19", "reference_19", "참조 인물 19", "female", "rabbit"),
    _person("ref20", "reference_20", "참조 인물 20", "female", "rabbit"),
    _person("ref21", "reference_21", "참조 인물 21", "male", "rabbit"),
    _person("ref22", "reference_22", "참조 인물 22", "male", "rabbit"),
    _person("ref23", "reference_23", "참조 인물 23", "male", "rabbit"),
    _person("ref24", "reference_24", "참조 인물 24", "male", "rabbit"),
    _person("ref25", "reference_25", "참조 인물 25", "female", "fox"),
    _person("ref26", "reference_26", "참조 인물 26", "female", "fox"),
    _person("ref27", "reference_27", "참조 인물 27", "female", "fox"),
    _person("ref28", "reference_28", "참조 인물 28", "female", "fox"),
    _person("ref29", "reference_29", "참조 인물 29", "male", "fox"),
    _person("ref30", "reference_30", "참조 인물 30", "male", "fox"),
    _person("ref31", "reference_31", "참조 인물 31", "male", "fox"),
    _person("ref32", "reference_32", "참조 인물 32", "male", "fox"),
    _person("ref33", "reference_33", "참조 인물 33", "female", "deer"),
    _person("ref34", "reference_34", "참조 인물 34", "female", "deer"),
    _person("ref35", "reference_35", "참조 인물 35", "female", "deer"),
    _person("ref36", "reference_36", "참조 인물 36", "female", "deer"),
    _person("ref37", "reference_37", "참조 인물 37", "male", "deer"),
    _person("ref38", "reference_38", "참조 인물 38", "male", "deer"),
    _person("ref39", "reference_39", "참조 인물 39", "male", "deer"),
    _person("ref40", "reference_40", "참조 인물 40", "male", "deer"),
    _person("ref41", "reference_41", "참조 인물 41", "female", "turtle"),
    _person("ref42", "reference_42", "참조 인물 42", "female", "turtle"),
    _person("ref43", "reference_43", "참조 인물 43", "female", "turtle"),
    _person("ref44", "reference_44", "참조 인물 44", "female", "turtle"),
    _person("ref45", "reference_45", "참조 인물 45", "female", "hamster"),
    _person("ref46", "reference_46", "참조 인물 46", "female", "hamster"),
    _person("ref47", "reference_47", "참조 인물 47", "female", "hamster"),
    _person("ref48", "reference_48", "참조 인물 48", "female", "hamster"),
    _person("ref49", "reference_49", "참조 인물 49", "female", "snake"),
    _person("ref50", "reference_50", "참조 인물 50", "female", "snake"),
    _person("ref51", "reference_51", "참조 인물 51", "female", "snake"),
    _person("ref52", "reference_52", "참조 인물 52", "female", "snake"),
    _person("ref53", "reference_53", "참조 인물 53", "male", "snake"),
    _person("ref54", "reference_54", "참조 인물 54", "male", "snake"),
    _person("ref55", "reference_55", "참조 인물 55", "male", "snake"),
    _person("ref56", "reference_56", "참조 인물 56", "male", "snake"),
    _person("ref57", "reference_57", "참조 인물 57", "female", "dinosaur"),
    _person("ref58", "reference_58", "참조 인물 58", "female", "dinosaur"),
    _person("ref59", "reference_59", "참조 인물 59", "female", "dinosaur"),
    _person("ref60", "reference_60", "참조 인물 60", "female", "dinosaur"),
    _person("ref61", "reference_61", "참조 인물 61", "male", "dinosaur"),
    _person("ref62", "reference_62", "참조 인물 62", "male", "dinosaur"),
    _person("ref63", "reference_63", "참조 인물 63", "male", "dinosaur"),
    _person("ref64", "reference_64", "참조 인물 64", "male", "dinosaur"),
    _person("ref65", "reference_65", "참조 인물 65", "male", "wolf"),
    _person("ref66", "reference_66", "참조 인물 66", "male", "wolf"),
    _person("ref67", "reference_67", "참조 인물 67", "male", "wolf"),
    _person("ref68", "reference_68", "참조 인물 68", "male", "wolf"),
)

PEOPLE_BY_FILE_PREFIX = {person.file_prefix: person for person in REFERENCE_PEOPLE}

_GROUP_ALIASES = {
    "female": "female",
    "woman": "female",
    "여성": "female",
    "여자": "female",
    "male": "male",
    "man": "male",
    "남성": "male",
    "남자": "male",
}


def normalize_analysis_group(value: str) -> str:
    """Normalize an explicit user-selected analysis group."""
    key = str(value).strip().lower()
    try:
        return _GROUP_ALIASES[key]
    except KeyError as exc:
        raise ValueError(f"지원하지 않는 분석 그룹입니다: {value!r}") from exc


def labels_for_group(value: str) -> tuple[str, ...]:
    return ANALYSIS_GROUP_LABELS[normalize_analysis_group(value)]

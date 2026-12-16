
"""Detect, classify, and process duplicate weather measurements."""

from copy import deepcopy


MEASUREMENT_FIELDS = {
    "TMAX": ("tmax_c", "tmax_attributes"),
    "TMIN": ("tmin_c", "tmin_attributes"),
    "PRCP": ("prcp_mm", "prcp_attributes"),
}

DUPLICATE_POLICIES = {
    "standard",
    "strict",
}


class DuplicateHandlingError(Exception):
    """Raised when duplicate processing receives invalid input."""


def _attribute_signature(attributes):
    """Return the relevant attributes used to compare observations."""

    attributes = attributes or {}

    return (
        attributes.get("mflag"),
        attributes.get("qflag"),
        attributes.get("sflag"),
        attributes.get("observation_time"),
    )


def _record_signature(record, value_field, attributes_field):
    """Return the value and attributes used for duplicate comparison."""

    return (
        record.get(value_field),
        _attribute_signature(record.get(attributes_field)),
    )


def detect_duplicates(observations):
    """Identify identical and conflicting measurement-level duplicates."""

    if not isinstance(observations, list):
        raise DuplicateHandlingError(
            "Observations must be provided as a list."
        )

    groups = {}

    for index, record in enumerate(observations):
        if not isinstance(record, dict):
            raise DuplicateHandlingError(
                "Each observation must be a dictionary."
            )

        station_id = record.get("station_id")
        observation_date = record.get("date")

        if not station_id or observation_date is None:
            continue

        for measurement_code, (
            value_field,
            attributes_field,
        ) in MEASUREMENT_FIELDS.items():

            key = (
                station_id,
                observation_date,
                measurement_code,
            )

            groups.setdefault(key, []).append({
                "record_index": index,
                "value": record.get(value_field),
                "attributes": deepcopy(
                    record.get(attributes_field) or {}
                ),
                "signature": _record_signature(
                    record,
                    value_field,
                    attributes_field,
                ),
            })

    duplicate_groups = []

    for key, entries in groups.items():
        if len(entries) < 2:
            continue

        signatures = {
            entry["signature"]
            for entry in entries
        }

        classification = (
            "identical"
            if len(signatures) == 1
            else "conflicting"
        )

        duplicate_groups.append({
            "station_id": key[0],
            "date": key[1],
            "measurement": key[2],
            "classification": classification,
            "record_indices": [
                entry["record_index"]
                for entry in entries
            ],
        })

    return duplicate_groups


def apply_duplicate_policy(observations, duplicate_groups, policy="standard"):
    """Apply a duplicate policy and preserve source observations."""

    if policy not in DUPLICATE_POLICIES:
        raise DuplicateHandlingError(
            f"Unsupported duplicate policy: {policy!r}."
        )

    if not isinstance(observations, list):
        raise DuplicateHandlingError(
            "Observations must be provided as a list."
        )

    processed = deepcopy(observations)

    actions = []

    for group in duplicate_groups:
        classification = group["classification"]
        measurement_code = group["measurement"]
        indices = group["record_indices"]

        if not indices:
            continue

        if classification == "identical" and policy == "standard":
            excluded_indices = indices[1:]
            action = "retained_one_identical_instance"

        else:
            excluded_indices = indices
            action = (
                "excluded_conflicting_group"
                if classification == "conflicting"
                else "excluded_identical_group_strict"
            )

        for index in excluded_indices:
            if index < 0 or index >= len(processed):
                raise DuplicateHandlingError(
                    f"Invalid duplicate record index: {index}."
                )

            validation = processed[index].setdefault(
                "validation",
                {},
            )

            measurements = validation.setdefault(
                "measurements",
                {},
            )

            result = measurements.setdefault(
                measurement_code,
                {
                    "is_valid": True,
                    "eligible": True,
                    "issues": [],
                },
            )

            result["eligible"] = False
            result["issues"].append(
                f"Excluded by duplicate policy: {action}."
            )

        actions.append({
            "station_id": group["station_id"],
            "date": group["date"],
            "measurement": measurement_code,
            "classification": classification,
            "policy": policy,
            "action": action,
            "record_indices": list(indices),
            "excluded_indices": list(excluded_indices),
        })

    return {
        "observations": processed,
        "duplicate_groups": deepcopy(duplicate_groups),
        "actions": actions,
        "summary": {
            "total_groups": len(duplicate_groups),
            "identical_groups": sum(
                group["classification"] == "identical"
                for group in duplicate_groups
            ),
            "conflicting_groups": sum(
                group["classification"] == "conflicting"
                for group in duplicate_groups
            ),
            "policy": policy,
        },
    }


def process_duplicates(observations, policy="standard"):
    """Detect duplicates and apply the selected policy."""

    duplicate_groups = detect_duplicates(observations)

    return apply_duplicate_policy(
        observations,
        duplicate_groups,
        policy=policy,
    )

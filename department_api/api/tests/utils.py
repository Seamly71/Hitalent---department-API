from zoneinfo import ZoneInfo

from department_api.settings import TIME_ZONE


def timestamp_to_drf_format(timestamp):
    drf_format = timestamp.astimezone(
        ZoneInfo(TIME_ZONE)
    ).strftime(
        '%Y-%m-%dT%H:%M:%S.%f%z'
    )
    return f'{drf_format[:-2]}:{drf_format[-2:]}'
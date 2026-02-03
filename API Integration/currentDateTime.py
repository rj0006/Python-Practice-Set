from datetime import datetime, timedelta

# Get current date and time
current_datetime = datetime.now()
# Set start date time to the beginning of the current day
start_datetime = current_datetime.replace(hour=0, minute=0, second=1)
# Set end date time to the end of the current day
end_datetime = current_datetime.replace(hour=23, minute=59, second=59)
# Convert datetime objects to Unix timestamps
start_timestamp = int(start_datetime.timestamp())
end_timestamp = int(end_datetime.timestamp())
print("startDateTime:", start_timestamp)
print("endDateTime:", end_timestamp)


# Format startDateTime
start_datetime = current_datetime.replace(hour=0, minute=0, second=1)
start_datetime_str = start_datetime.strftime("%Y%m%d%H%M%S")
# Format endDateTime
end_datetime = current_datetime.replace(hour=23, minute=59, second=59)
end_datetime_str = end_datetime.strftime("%Y%m%d%H%M%S")
print("startDateTime:", start_datetime_str)
print("endDateTime:", end_datetime_str)
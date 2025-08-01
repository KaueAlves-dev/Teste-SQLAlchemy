import json

def build_error_message(error: ValueError):
  error_data = error.args[0]
  return json.dumps(error_data), error_data['status_code']
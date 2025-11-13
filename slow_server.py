from flask import Flask, request, jsonify, abort, make_response
import time

app = Flask(__name__)

@app.route("/delay", methods=["GET", "POST"])
def delay():
  """
  Expected JSON body:
      {"seconds": <number>}
  or a query string ?seconds=<number>
  """
  # Try JSON first, fall back to query string
  if request.is_json:
    data = request.get_json(silent=True) or {}
    seconds = data.get("seconds")
  else:
    seconds = request.args.get("seconds", type=float)

  # Validate the input
  if seconds is None:
    return make_response(
      jsonify(error="Missing 'seconds' parameter."), 400
    )
  try:
    seconds = float(seconds)
    if seconds < 0:
      raise ValueError()
  except (ValueError, TypeError):
    return make_response(
      jsonify(error="'seconds' must be a non‑negative number."),
      400,
    )

  # Perform the delay
  time.sleep(seconds)

  # Return 204 No Content
  return "", 204


if __name__ == "__main__":
  app.run(host="0.0.0.0", port=5000)

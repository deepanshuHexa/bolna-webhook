from flask import Flask, request
import logging

app = Flask(__name__)

# Enable debug logging
logging.basicConfig(level=logging.DEBUG)

@app.route('/webhook', methods=['POST'])
def webhook():
    try:
        data = request.get_json(silent=True)
        if data is None:
            data = request.form.to_dict()  # fallback for form/webhook data
        
        app.logger.debug(f"Received webhook data: {data}")
        print("Received webhook data:", data)

        return {"status": "success", "received": data}, 200
    
    except Exception as e:
        app.logger.error(f"Error processing webhook: {e}")
        return {"status": "error", "message": str(e)}, 500


if __name__ == '__main__':
    app.run(host="0.0.0.0", port=5000, debug=True)

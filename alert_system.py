from twilio.rest import Client
import googlemaps

# Twilio function to send alert messages
def send_alert():
    account_sid = 'your_account_sid'
    auth_token = 'your_auth_token'
    client = Client(account_sid, auth_token)

    message = client.messages.create(
        body="Accident Detected! Please respond immediately.",
        from_='+1234567890',
        to='+0987654321'
    )
    print(f"Alert sent: {message.sid}")

# Google Maps function to find nearby hospitals
def get_nearby_hospitals(location):
    gmaps = googlemaps.Client(key='your_google_maps_api_key')
    hospitals = gmaps.places_nearby(location, radius=5000, type='hospital')

    for hospital in hospitals['results']:
        print(f"Hospital: {hospital['name']} - Address: {hospital['vicinity']}")

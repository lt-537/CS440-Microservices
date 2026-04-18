from flask import Flask, jsonify, request
import requests

# create the gateway app
app = Flask(__name__)

# define service locatrions
SERVICES = {
    # 'book_service' : 'http://book-service:5001',
    # 'review_service' : 'http://review-service:5002'
    'book_service' : 'http://localhost:5001',
    'review_service' : 'http://localhost:5002'
}

class APIGateway:
    @staticmethod
    def forward_request(service_name, path, method, data=None):
        url = f"{SERVICES[service_name]}{path}"
        try:
            if method == 'GET':
                response = requests.get(url)
            elif method == 'POST':
                response = requests.post(url, json=data)
            elif method == 'PUT':
                response = requests.put(url, json=data)
            elif method == 'DELETE':
                response = requests.delete(url)
            return response.json()
        except:
            return {'error' : 'service unavailable'}
        

# API Gateway routes
@app.route('/api/books', methods=['GET'])
def get_books():
    return jsonify(APIGateway.forward_request(
        'book_service',
        '/api/books',
        method='GET'
    ))

@app.route('/api/books', methods=['POST'])
def create_books():
    return jsonify(APIGateway.forward_request(
        'book_service',
        '/api/books',
        method='POST',
        data=request.get_json()
    ))

@app.route('/api/books/<book_id>', methods=['GET'])
def get_book(book_id):
    return jsonify(APIGateway.forward_request(
        'book_service',
        f'/api/books/{book_id}',
        method='GET'
    ))

@app.route('/api/books/<book_id>', methods=['PUT'])
def update_book(book_id):
    return jsonify(APIGateway.forward_request(
        'book_service',
        f'/api/books/{book_id}',
        method='PUT',
        data=request.get_json()
    ))

@app.route('/api/books/<book_id>', methods=['DELETE'])
def delete_book(book_id):
    return jsonify(APIGateway.forward_request(
        'book_service',
        f'/api/books/{book_id}',
        method='DELETE'
    ))

@app.route('/api/reviews/<book_id>', methods=['GET'])
def get_reviews(book_id):
    return jsonify(APIGateway.forward_request(
        'review_service',
        f'/api/reviews/{book_id}',
        method='GET'
    ))

@app.route('/api/reviews', methods=['POST'])
def add_review():
    return jsonify(APIGateway.forward_request(
        'review_service',
        '/api/reviews',
        method='POST',
        data=request.get_json()
    ))

@app.route('/api/reviews/<review_id>', methods=['PUT'])
def update_review(review_id):
    return jsonify(APIGateway.forward_request(
        'review_service',
        f'/api/reviews/{review_id}',
        method='PUT',
        data=request.get_json()
    ))

@app.route('/api/reviews/<review_id>', methods=['DELETE'])
def delete_review(review_id):
    return jsonify(APIGateway.forward_request(
        'review_service',
        f'/api/reviews/{review_id}',
        method='DELETE'
    ))

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000) 
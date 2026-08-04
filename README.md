# Smart Parking Lot & EV Charging Station Management System

## Project Overview

## Features

## Technologies Used

- Python
- Flask
- JSON
- Object-Oriented Programming
- REST API

## Folder Structure

## Installation

pip install -r requirements.txt

## Running CLI

python main.py

## Running API

python api.py

## REST Endpoints

POST /lots

GET /lots

POST /lots/<lot_id>/spots

GET /spots/<spot_id>

PATCH /spots/<spot_id>

DELETE /spots/<spot_id>

POST /vehicles

POST /sessions/check-in

POST /sessions/<session_id>/check-out

POST /sessions/<session_id>/charging/start

POST /sessions/<session_id>/charging/stop

GET /vehicles/<plate>/status

GET /sessions/active

GET /vehicles/<plate>/history

GET /report

## Sample Requests

(Add sample curl or Postman requests)

## License
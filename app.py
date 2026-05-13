from flask import Flask, request, jsonify
from ultralytics import YOLO
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

model = YOLO("C:/Users/sanad/Desktop/best.pt")

class_map = {
  0: 'Speed limit (20km/h)',       
    1: 'Speed limit (30km/h)',       
    2: 'No passing veh over 3.5 tons', 
    3: 'Right-of-way at intersection', 
    4: 'Priority road',               
    5: 'Yield',                       
    6: 'Stop',                        
    7: 'No vehicles',                 
    8: 'Veh > 3.5 tons prohibited',   
    9: 'No entry',                    
    10: 'General caution',            
    11: 'Dangerous curve left',       
    12: 'Speed limit (50km/h)',       
    13: 'Dangerous curve right',      
    14: 'Double curve',              
    15: 'Bumpy road',                 
    16: 'Slippery road',             
    17: 'Road narrows on the right',  
    18: 'Road work',                  
    19: 'Traffic signals',            
    20: 'Pedestrians',               
    21: 'Children crossing',          
    22: 'Bicycles crossing',          
    23: 'Speed limit (60km/h)',       
    24: 'Beware of ice/snow',         
    25: 'Wild animals crossing',      
    26: 'End speed + passing limits', 
    27: 'Turn right ahead',           
    28: 'Turn left ahead',            
    29: 'Ahead only',                 
    30: 'Go straight or right',       
    31: 'Go straight or left',        
    32: 'Keep right',                 
    33: 'Keep left',                  
    34: 'Speed limit (70km/h)',       
    35: 'Roundabout mandatory',       
    36: 'End of no passing',          
    37: 'End no passing veh > 3.5 tons', 
    38: 'Speed limit (80km/h)',       
    39: 'End of speed limit (80km/h)', 
    40: 'Speed limit (100km/h)',      
    41: 'Speed limit (120km/h)',      
    42: 'No passing'
}


@app.route("/predict", methods=["POST"])
def predict():
    file = request.files["image"]

    filepath = "temp.jpg"
    file.save(filepath)

    results = model(filepath)

    class_id = int(results[0].probs.top1)
    confidence = float(results[0].probs.top1conf)

    class_name = class_map[class_id]

    return jsonify({
      
        "class_name": class_name,
        "confidence": confidence
    })


if __name__ == "__main__":
    app.run(debug=True)

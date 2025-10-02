from fastapi.encoders import jsonable_encoder
from fastapi.responses import JSONResponse



#Convert SQLAlchemy Objects to Json to return via API
    
def get_json(item): 

    json_compatible_item_data = jsonable_encoder(item)

    return JSONResponse(content=json_compatible_item_data)
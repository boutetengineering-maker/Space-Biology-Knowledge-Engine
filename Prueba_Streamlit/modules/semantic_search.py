import pandas as pd

def search_publications(query):
    # Placeholder: simulación de resultados
    data = {
        "Title": [
            "Muscle Atrophy in Rodents Exposed to Microgravity",
            "Effects of Spaceflight on Skeletal Muscle in Mice"
        ],
        "Year": [2018, 2020],
        "DOI": ["10.1001/study1", "10.1022/study2"]
    }
    df = pd.DataFrame(data)
    return df

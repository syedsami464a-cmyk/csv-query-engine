from flask import Flask, request, jsonify, send_from_directory
import pandas as pd
import os
from query_engine import QueryEngine

app = Flask(__name__, static_folder="static")

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

tables = {}

@app.route("/")
def home():
    return send_from_directory(app.static_folder, "index.html")


@app.route("/upload", methods=["POST"])
def upload_csv():
    files = request.files.getlist("csv_files")

    for file in files:
        path = os.path.join(UPLOAD_FOLDER, file.filename)
        file.save(path)
        df = pd.read_csv(path)
        df = df.loc[:, ~df.columns.str.contains("^Unnamed")]
        tables[file.filename] = df
        
    print("Tables loaded:", tables.keys())
    return jsonify({"message": "CSV uploaded successfully"})


@app.route("/query", methods=["POST"])
def run_query():
    data = request.json
    filename = data.get("table")
    query = data.get("query")

    if filename not in tables:
        return jsonify({"error": "CSV not uploaded"}), 400

    df = tables[filename]
    engine = QueryEngine(df)

    if query is None or query.strip() == "":
        return jsonify({"error": "Query cannot be empty"}), 400

    q = query.strip().lower()

    try:
        parts = q.split()

        # HEAD
        if parts[0] == "head":
            if len(parts) == 1:
                result = engine.head_5()
            else:
                result = engine.head_n(int(parts[1]))

        # TAIL
        elif parts[0] == "tail":
            if len(parts) == 1:
                result = engine.tail_5()
            else:
                result = engine.tail_n(int(parts[1]))

        # INFO
        elif q == "info":
            return jsonify({"info": df.info()})

        # DESCRIBE
        elif q == "describe":
            result = engine.describe()

        # DTYPES
        elif q == "dtypes":
            result = engine.dtypes().to_frame("dtype")

        # ISNULL
        elif q == "isnull":
            result = engine.isNull().to_frame("null_count")

        # ISDUPLICATE
        elif q == "isduplicate":
            return jsonify({"duplicate_count": int(engine.isDuplicate())})

        # DROP NULL
        elif q == "dropnull":
            result = engine.dropNull()

        # DROP DUPLICATE
        elif q == "dropduplicate":
            result = engine.dropDuplicate()

        # TRIM WHITESPACE
        elif q == "trimwhitespace":
            result = engine.trimWhiteSpace()

        # ORDER BY column asc/desc
        elif parts[0] == "orderby":
            col = parts[1]
            order = True if len(parts) == 2 or parts[2] == "asc" else False
            result = engine.order_by(col, ascending=order)

        # GROUP BY column sum/mean/max/min
        elif parts[0] == "groupby":
            by = parts[1]
            agg = parts[2]
            result = engine.group_by(by, agg)

        # NORMAL FILTER
        else:
            result = engine.filter(query)

        return result.to_json(orient="records")

    except Exception as e:
        return jsonify({"error": str(e)}), 400



if __name__ == "__main__":
    # app.run(debug=True)
    app.run(host="0.0.0.0", port=10000)

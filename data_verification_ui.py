#!/usr/bin/env python3
"""
Data Verification UI - View images and edit extracted data
"""
from flask import Flask, render_template, request, jsonify, send_file
import pandas as pd
import os
from document_schemas import get_schema

app = Flask(__name__)

# CSV file path
CSV_FILE = "compiled_dataset_updated - compiled_dataset_updated.csv(1).csv"

def load_data():
    """Load CSV data"""
    return pd.read_csv(CSV_FILE)

def save_data(df):
    """Save CSV data"""
    df.to_csv(CSV_FILE, index=False)



@app.route('/')
def index():
    """Main page"""
    return render_template('verification.html')

@app.route('/api/data')
def get_data():
    """Get all data"""
    df = load_data()
    records = []
    
    for idx, row in df.iterrows():
        records.append({
            'id': int(row['id']) if pd.notna(row['id']) else idx,
            'appid': row['appid'] if pd.notna(row['appid']) else '',
            'path': row['path'] if pd.notna(row['path']) else '',
            'doc_type': row['doc_type'] if pd.notna(row['doc_type']) else '',
            'expected_output': row['expected_output'] if pd.notna(row['expected_output']) else ''
        })
    
    return jsonify(records)

@app.route('/api/record/<int:record_id>')
def get_record(record_id):
    """Get single record"""
    df = load_data()
    row = df[df['id'] == record_id].iloc[0]
    
    return jsonify({
        'id': int(row['id']),
        'appid': row['appid'] if pd.notna(row['appid']) else '',
        'path': row['path'] if pd.notna(row['path']) else '',
        'doc_type': row['doc_type'] if pd.notna(row['doc_type']) else '',
        'expected_output': row['expected_output'] if pd.notna(row['expected_output']) else ''
    })

@app.route('/api/save', methods=['POST'])
def save_record():
    """Save edited record"""
    data = request.json
    record_id = data['id']
    expected_output = data['expected_output']
    
    df = load_data()
    
    # Update the record
    df.loc[df['id'] == record_id, 'expected_output'] = expected_output
    
    save_data(df)
    
    return jsonify({'success': True, 'message': 'Record saved successfully'})

@app.route('/api/image/<path:image_path>')
def get_image(image_path):
    """Serve image file"""
    if os.path.exists(image_path):
        return send_file(image_path)
    else:
        return jsonify({'error': 'Image not found'}), 404

@app.route('/api/schema/<doc_type>')
def get_doc_schema(doc_type):
    """Get schema for document type"""
    schema = get_schema(doc_type)
    if schema:
        return jsonify({
            'fields': list(schema['fields'].keys()),
            'description': schema['description']
        })
    return jsonify({'fields': [], 'description': 'Unknown'})

if __name__ == '__main__':
    port = int(os.environ.get("PORT", 5007))
    app.run(host="0.0.0.0", port=port, debug=True)

\"\"\"
YouTube Virality Prediction - Data Cleaning Module
Team Members: Chandana Kumar Poli, Bhavita Thummunuru, Sai, Ashritha Katta
Course: MSCAIJAN26I

This script performs the initial ETL (Extract, Transform, Load) process to prepare
the raw YouTube Trending dataset for machine learning analysis.
\"\"\"

import pandas as pd
import numpy as np
import os

def clean_youtube_data(input_path, output_path):
    print(f\"Reading raw data from {input_path}...\")
    
    # Load dataset in chunks to handle large file sizes
    chunks = []
    for chunk in pd.read_csv(input_path, chunksize=100000):
        # 1. Feature Selection: Remove unnecessary or high-cardinality strings
        columns_to_drop = ['video_description', 'video_thumbnail_url', 'video_category_id']
        chunk = chunk.drop(columns=[col for col in columns_to_drop if col in chunk.columns])
        
        # 2. Handling Missing Values
        chunk = chunk.dropna(subset=['video_title', 'video_view_count'])
        
        # 3. Data Type Standardization
        chunk['video_published_at'] = pd.to_datetime(chunk['video_published_at'])
        
        # 4. Deduplication: Keep the latest record for each video ID
        chunk = chunk.sort_values('video_published_at', ascending=False)
        chunk = chunk.drop_duplicates(subset='video_id', keep='first')
        
        chunks.append(chunk)

    # Combine and perform final cleaning
    full_df = pd.concat(chunks)
    full_df = full_df.drop_duplicates(subset='video_id', keep='first')

    print(f\"Cleaning complete. Final record count: {len(full_df)}\")
    
    # Save processed data
    full_df.to_csv(output_path, index=False)
    print(f\"Cleaned data saved to {output_path}\")

if __name__ == \"__main__\":
    # Configuration
    RAW_DATA = '../data/youtube_trending_1m_cleaned.csv' # Adjust based on run location
    CLEAN_DATA = '../data/youtube_virality_final.csv'
    
    # Run the cleaning pipeline if the raw file exists
    if os.path.exists(RAW_DATA):
        clean_youtube_data(RAW_DATA, CLEAN_DATA)
    else:
        print(\"Source data not found. Please verify the 'data/' directory content.\")

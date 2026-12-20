import pandas as pd
from google_play_scraper import reviews, Sort
from pathlib import Path
Path('data').mkdir(exist_ok=True)
rows, _ = reviews('com.whatsapp', lang='en', country='in', sort=Sort.NEWEST, count=300)
df = pd.DataFrame(rows)[['reviewId','content','score','at']].rename(columns={'reviewId':'review_id','content':'review_text','score':'rating','at':'date'})
df.to_csv('data/reviews.csv', index=False)
print('Collected', len(df), 'reviews')

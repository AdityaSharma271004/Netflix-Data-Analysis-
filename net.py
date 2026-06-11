# import required libraries
import pandas as pd
import matplotlib.pyplot as plt

#load the data
df = pd.read_csv("/kaggle/input/datasets/adityasharma271004/netflix-data-csv/netflix_titles.csv")


#clean the data
df = df.dropna(subset = ['type','release_year','rating','country','duration'])

type_counts = df['type'].value_counts()
plt.figure(figsize=(6,4))
plt.bar(type_counts.index, type_counts.values, color = ['skyblue','orange'])
plt.title('Number of movies v/s shows on Netflix')
plt.xlabel('Type')
plt.ylabel('Count')
plt.tight_layout()
# plt.savefig('movies_vs_tvshows.png')
plt.show()


rating_counts = df['rating'].value_counts()
plt.figure(figsize= (10,8))
plt.pie(rating_counts, labels = rating_counts.index , autopct = '%1.1f%%', startangle = 90)
plt.tight_layout()
# plt.savefig('Movies_rating.png')
plt.show()


movie_df = df[df['type']== 'Movie'].copy()
movie_df['duration_int']= movie_df['duration'].str.replace(' min','').astype(int)

plt.figure(figsize = (8,6))
plt.hist(movie_df['duration_int'],bins = 30 , color = 'purple', edgecolor = 'black')
plt.title('Distribution of Movies Duration')
plt.xlabel('Duration(minutes)')
plt.ylabel('Number of movies')
plt.tight_layout()
plt.show()

release_count = df['release_year'].value_counts().sort_index()
plt.figure(figsize  =(10,6))
plt.scatter(release_count.index, release_count.values, color = 'red')
plt.title('Release year v/s Number of shows')
plt.xlabel('Realease year')
plt.ylabel('Number of shows')
plt.tight_layout()
plt.show()


country_counts = df['country'].value_counts().head(10)
plt.figure(figsize=(8,6))
plt.barh(country_counts.index, country_counts.values, color = "aqua")
plt.xlabel('Number of shows')
plt.ylabel('Country')
plt.tight_layout()
plt.show()

content_by_year = df.groupby(['release_year','type']).size().unstack().fillna(0)
fig,ax = plt.subplots(1,2,figsize=(12,5))


#first subplots: movies
ax[0].plot(content_by_year.index, content_by_year['Movie'],color= 'lightblue')
ax[0].set_title('Movies released per year')
ax[0].set_xlabel('Year')
ax[0].set_ylabel('Number of movies')

#second subplots: tv shows
ax[0].plot(content_by_year.index, content_by_year['TV Show'],color= 'orange')
ax[0].set_title('tv shows released per year')
ax[0].set_xlabel('Year')
ax[0].set_ylabel('Number of shows')

fig.suptitle('Comparison of movies and tv shows released per year')

plt.tight_layout()
plt.show()

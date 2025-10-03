import re
from collections import Counter

from wordcloud import WordCloud

import exp


def fetch_stats(df,selected_user):
    if selected_user != 'Overall':
        df = df[df['users'] == selected_user]

    num_messages = df.shape[0]

    words = []
    for message in df['message']:
        words.extend(message.split())

    num_media_messages = df[df['message'] == '<Media omitted>\n'].shape[0]

    num_links = 0
    import re
    url_pattern = r'http[s]?://(?:[a-zA-Z]|[0-9]|[$-_@.&+]|[!*\\(\\),]|(?:%[0-9a-fA-F][0-9a-fA-F]))+'
    for message in df['message']:
        links = re.findall(url_pattern, message)
        num_links += len(links)

    return num_messages, len(words), num_media_messages, num_links


def most_busy_users(df):
    x = df['users'].value_counts().head()
    df = round((df['users'].value_counts() / df.shape[0]) * 100, 2).reset_index().rename(columns={'index': 'name', 'users': 'percent'})
    return x,df


def remove_links(text):
    # remove http, https, www, etc.
    return re.sub(r'http\S+|www\.\S+', '', text)

def create_wordcloud(selected_user, df):

    if selected_user != 'Overall':
        df = df[df['users'] == selected_user]

    temp = df[df['users'] != 'group notifications']
    temp = temp[
        ~temp['message'].str.contains(
            r'<Media omitted>|This message was deleted|You deleted this message|Missed voice call|Missed video call',
            na=False)
    ]



    wc  = WordCloud(width=500, height=500, min_font_size=10, background_color='white')
    temp['message'] = temp['message'].apply(remove_stopwords)
    temp = temp[~temp['message'].str.contains(r'http\S+|www\.\S+', na=False)]
    df_wc = wc.generate(temp['message'].str.cat(sep=" "))
    return df_wc




def remove_stopwords(message):
    y = []
    for word in message.lower().split():
        if word not in exp.set_s:
            y.append(word)
    return " ".join(y)


def most_common_words(selected_user, df):
    from collections import Counter
    import pandas as pd
    if selected_user != 'Overall':
        df = df[df['users'] == selected_user]


    temp = df[df['users'] != 'group notifications']
    temp = temp[temp['message'] != '<Media omitted>\n']

    words = []
    for message in temp['message']:
        for word in message.lower().split():
            if word not in exp.set_s:
                words.append(word)

    common_words = pd.DataFrame(Counter(words).most_common(25))
    return common_words


import emoji

def emoji_analysier(selected_user, df):
    import pandas as pd
    if selected_user != 'Overall':
        df = df[df['users'] == selected_user]

    emojis = []
    for message in df['message']:
        emojis.extend([c for c in message if emoji.is_emoji(c)])

    emoji_df = pd.DataFrame(Counter(emojis).most_common(len(Counter(emojis))))
    return emoji_df




def monthly_timeline(selected_user, df):
    if selected_user != 'Overall':
        df = df[df['users'] == selected_user]

    timeline = df.groupby(['year', 'month_num', 'month']).count()['message'].reset_index()
    time = []
    for i in range(timeline.shape[0]):
        time.append(timeline['month'][i] + "-" + str(timeline['year'][i]))

    timeline['time'] = time
    return timeline


def week_activity_map(selected_user, df):

    if selected_user != 'Overall':
        df = df[df['users'] == selected_user]

    return df['day_name'].value_counts()



def month_activity_map(selected_user, df):

    if selected_user != 'Overall':
        df = df[df['users'] == selected_user]

    return df['month'].value_counts()



def activity_heatmap(selected_user,df):

    if selected_user != 'Overall':
        df = df[df['user'] == selected_user]

    user_heatmap = df.pivot_table(index='day_name', columns='period', values='message', aggfunc='count').fillna(0)

    return user_heatmap



def daily_timeline(selected_user, df):
    if selected_user != 'Overall':
        df = df[df['users'] == selected_user]

    daily_time = df.groupby('only_date').count()['message'].reset_index()
    return daily_time
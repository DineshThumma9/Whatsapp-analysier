


import streamlit as st
from matplotlib import pyplot as plt

import helper
import preprocess
from helper import most_common_words

st.sidebar.title("Whatapp chat analyizer")
uploaded_file = st.sidebar.file_uploader("Upload a file")
if uploaded_file is not None:
    bytes_data = uploaded_file.getvalue()
    data = bytes_data.decode("utf-8")
    df = preprocess.preprocess(data)


    user_list = df["users"].unique().tolist()
    user_list.remove("group notifications")
    user_list.sort()
    user_list.insert(0, "Overall")
    selected_user = st.sidebar.selectbox("Show analysis wrt", user_list)

    titles = ["Total Messages", "Total Words", "Media Shared", "Links Shared"]
    cols = st.columns(4)
    if st.sidebar.button("Analyze"):
        stats = helper.fetch_stats(df, selected_user)

        for i in range(len(cols)):
            with cols[i]:
                st.header(titles[i])
                st.text(stats[i])

    st.title("Monthly Timeline")
    timeline = helper.monthly_timeline(selected_user, df)
    fig, ax = plt.subplots()
    ax.plot(timeline['time'], timeline['message'], color='green')
    plt.xticks(rotation='vertical')
    st.pyplot(fig)
    st.title("Daily Timeline")
    daily_timeline = helper.daily_timeline(selected_user, df)
    fig, ax = plt.subplots()
    ax.plot(daily_timeline['only_date'], daily_timeline['message'], color='black')
    plt.xticks(rotation='vertical')
    st.pyplot(fig)
    st.title("Activity Map")
    col1, col2 = st.columns(2)
    with col1:
        st.header("Most Busy Day")
        busy_day = helper.week_activity_map(selected_user, df)
        fig, ax = plt.subplots()
        ax.bar(busy_day.index, busy_day.values, color='purple')
        plt.xticks(rotation='vertical')
        st.pyplot(fig)
    with col2:
        st.header("Most Busy Month")
        busy_month = helper.month_activity_map(selected_user, df)
        fig, ax = plt.subplots()
        ax.bar(busy_month.index, busy_month.values, color='orange')
        plt.xticks(rotation='vertical')
        st.pyplot(fig)
    st.title("Weekly Activity Map")
    user_heatmap = helper.activity_heatmap(selected_user, df)
    fig, ax = plt.subplots()
    ax = plt.imshow(user_heatmap)
    st.pyplot(fig)



    if  selected_user == 'Overall':
        st.title("Most Busy Users")
        x ,new_df= helper.most_busy_users(df)
        fig,ax = plt.subplots()
        ax.bar(x.index, x.values)
        st.pyplot(fig)
        col1, col2 = st.columns(2)

        with col1:
            fig, ax = plt.subplots()
            ax.bar(x.index, x.values)
            st.pyplot(fig)

        with col2:
            st.dataframe(new_df)

    st.title("WordCloud")
    df_wc = helper.create_wordcloud(selected_user, df)
    fig, ax = plt.subplots()
    ax.imshow(df_wc)
    st.pyplot(fig)

    most_common_words = helper.most_common_words(selected_user,df)
    st.dataframe(most_common_words)

    fig, ax = plt.subplots()
    ax.barh(most_common_words[0], most_common_words[1])
    st.pyplot(fig)


    emoji_df  = helper.emoji_analysier(selected_user,df)
    st.dataframe(emoji_df)

    st.title("Most Common Emojis")
    fig, ax = plt.subplots()
    col1,col2 = st.columns(2)

    with col1:
        st.dataframe(emoji_df)

    with col2:
        ax.pie(emoji_df[1], labels=emoji_df[0], autopct="%0.2f")
        st.pyplot(fig)





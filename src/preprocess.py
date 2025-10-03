import unicodedata
import re
import pandas as pd


def preprocess(data):
    # Normalize weird spaces like \u202f
    data = unicodedata.normalize("NFKC", data)
    pattern = r"\d{1,2}/\d{1,2}/\d{2,4},\s\d{1,2}:\d{2}\s*(?:am|pm)\s*-\s"
    messages = re.split(pattern, data)[1:]   # skip empty before first date
    dates = re.findall(pattern, data)
    df = pd.DataFrame({"user_msg": messages, "msg_date": dates})
    df['msg_date'] = pd.to_datetime(df['msg_date'], format='%d/%m/%y, %I:%M %p - ')
    users = []
    message = []
    for entry in df["user_msg"]:
        entry = re.split('([\w\W]+?):\s', entry)
        if entry[1:]:
            users.append(entry[1])
            message.append("".join(entry[2:]))
        else:
            users.append("group notifications")
            message.append(entry[0])

    df["users"] = users
    df["message"] = message

    df.drop(columns=["user_msg"], inplace=True)

    df['only_date'] = df['msg_date'].dt.date
    df['year'] = df['msg_date'].dt.year
    df['month_num'] = df['msg_date'].dt.month
    df['month'] = df['msg_date'].dt.month_name()
    df['day'] = df['msg_date'].dt.day
    df['day_name'] = df['msg_date'].dt.day_name()
    df['hour'] = df['msg_date'].dt.hour
    df['minute'] = df['msg_date'].dt.minute

    period = []
    for hour in df[['day_name', 'hour']]['hour']:
        if hour == 23:
            period.append(str(hour) + "-" + str('00'))
        elif hour == 0:
            period.append(str('00') + "-" + str(hour + 1))
        else:
            period.append(str(hour) + "-" + str(hour + 1))

    df['period'] = period

    return df



import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('results.csv')

def cleanData(df):
    df['timestamp'] = pd.to_datetime(df['timestamp'], unit='ms').dt.tz_localize('UTC').dt.tz_convert('Asia/Karachi')
    df['date'] = df['timestamp'].dt.date

    df = df.drop(columns=['_id', 'funbox', 'lazyMode', 'blindMode', 'bailedOut', 'tags', 'numbers', 'punctuation', 'quoteLength', 'afkDuration', 'rawWpm', 'consistency', 'charStats', 'incompleteTestSeconds', 'language', 'difficulty', 'timestamp', 'restartCount', 'testDuration'])

    df = df[df['mode'] == 'time']

    
    df['mode2'] = df['mode2']

    df = df.sort_values('date').reset_index(drop=True)
    df['session'] = df.index + 1

    return df


def personalBest(df):
    df_15  = df[df['mode2'] == '15']
    df_30  = df[df['mode2'] == '30']
    df_60  = df[df['mode2'] == '60']
    df_120 = df[df['mode2'] == '120']

    top3_15  = df_15.sort_values('wpm', ascending=False).head(3)
    top3_30  = df_30.sort_values('wpm', ascending=False).head(3)
    top3_60  = df_60.sort_values('wpm', ascending=False).head(3)
    top3_120 = df_120.sort_values('wpm', ascending=False).head(3)

    return top3_15, top3_30, top3_60, top3_120


def rolling_wpm(df):
    
    df['rolling_wpm'] = df.groupby('mode2')['wpm'].transform(lambda x: x.rolling(window=10).mean())
    
    df['rolling_acc'] = df.groupby('mode2')['acc'].transform(lambda x : x.rolling(window=10).mean())
    
    return df


def plateau(df):
    df['rolling_max'] = df.groupby('mode2')['wpm'].transform(lambda x: x.rolling(window=10).max())
    df['rolling_min'] = df.groupby('mode2')['wpm'].transform(lambda x: x.rolling(window=10).min())

    df['wpm_range'] = df['rolling_max'] - df['rolling_min']
    df['is_plateau'] = df['wpm_range'] < 8

    return df


def show_dashboard(df, top3_15, top3_30, top3_60, top3_120):

    df_15  = df[df['mode2'] == '15']
    df_30  = df[df['mode2'] == '30']
    df_60  = df[df['mode2'] == '60']
    df_120 = df[df['mode2'] == '120']

   
    plt.figure(figsize=(10, 5))

    plt.scatter(df_15['session'], df_15['wpm'], alpha=0.3, color='steelblue', s=15)
    plt.plot(df_15['session'], df_15['rolling_wpm'], color='steelblue', linewidth=2.5, label='Rolling Avg')
    plt.scatter(top3_15['session'], top3_15['wpm'], marker='*', color='gold', s=300, zorder=5, label='Top 3 PB')

    for s in df_15[df_15['is_plateau'] == True]['session']:
        plt.axvspan(s - 1, s, alpha=0.1, color='red')

    plt.title('15s Mode — WPM Progress')
    plt.xlabel('Session Number')
    plt.ylabel('WPM')
    plt.legend(loc='upper left')
    plt.tight_layout()
    plt.show()

 
    plt.figure(figsize=(10, 5))
 
    plt.scatter(df_30['session'], df_30['wpm'], alpha=0.3, color='green', s=15)
    plt.plot(df_30['session'], df_30['rolling_wpm'], color='green', linewidth=2.5, label='Rolling Avg')
    plt.scatter(top3_30['session'], top3_30['wpm'], marker='*', color='gold', s=300, zorder=5, label='Top 3 PB')

    for s in df_30[df_30['is_plateau'] == True]['session']:
        plt.axvspan(s - 1, s, alpha=0.1, color='red')

    plt.title('30s Mode — WPM Progress')
    plt.xlabel('Session Number')
    plt.ylabel('WPM')
    plt.legend(loc= 'upper left')
    plt.tight_layout()
    plt.show()


    plt.figure(figsize=(10, 5))

    plt.scatter(df_60['session'], df_60['wpm'], alpha=0.3, color='purple', s=15)
    plt.plot(df_60['session'], df_60['rolling_wpm'], color='purple', linewidth=2.5, label='Rolling Avg')
    plt.scatter(top3_60['session'], top3_60['wpm'], marker='*', color='gold', s=300, zorder=5, label='Top 3 PB')

    for s in df_60[df_60['is_plateau'] == True]['session']:
        plt.axvspan(s - 1, s, alpha=0.1, color='red')

    plt.title('60s Mode — WPM Progress')
    plt.xlabel('Session Number')
    plt.ylabel('WPM')
    plt.legend(loc='upper left')
    plt.tight_layout()
    plt.show()


    plt.figure(figsize=(10, 5))

    plt.scatter(df_120['session'], df_120['wpm'], alpha=0.3, color='crimson', s=15)
    plt.plot(df_120['session'], df_120['rolling_wpm'], color='crimson', linewidth=2.5, label='Rolling Avg')
    plt.scatter(top3_120['session'], top3_120['wpm'], marker='*', color='gold', s=300, zorder=5, label='Top 3 PB')

    for s in df_120[df_120['is_plateau'] == True]['session']:
        plt.axvspan(s - 1, s, alpha=0.1, color='red')

    plt.title('120s Mode — WPM Progress')
    plt.xlabel('Session Number')
    plt.ylabel('WPM')
    plt.legend(loc='upper left')
    plt.tight_layout()
    plt.show()


    plt.figure(figsize=(10, 5))

    plt.plot(df_15['session'],  df_15['rolling_acc'],  color='steelblue', linewidth=2.5, label='15s')
    plt.plot(df_30['session'],  df_30['rolling_acc'],  color='green',     linewidth=2.5, label='30s')
    plt.plot(df_60['session'],  df_60['rolling_acc'],  color='purple',    linewidth=2.5, label='60s')
    plt.plot(df_120['session'], df_120['rolling_acc'], color='crimson',   linewidth=2.5, label='120s')

    plt.title('Accuracy Over Time — All Modes')
    plt.xlabel('Session Number')
    plt.ylabel('Accuracy ')
    plt.yticks(range(80, 101, 2))
    plt.ylim(80, 100)   
    plt.legend(loc='lower left')
    plt.tight_layout()
    plt.show()


    plt.figure(figsize=(10, 5))

    plt.plot(df_15['session'],  df_15['rolling_wpm'],  color='steelblue', linewidth=2.5, label='15s')
    plt.plot(df_30['session'],  df_30['rolling_wpm'],  color='green',     linewidth=2.5, label='30s')
    plt.plot(df_60['session'],  df_60['rolling_wpm'],  color='purple',    linewidth=2.5, label='60s')
    plt.plot(df_120['session'], df_120['rolling_wpm'], color='crimson',   linewidth=2.5, label='120s')

    plt.title('Overall WPM Progress — All Modes')
    plt.xlabel('Session Number')
    plt.ylabel('WPM')
    plt.legend(loc = 'upper left')
    plt.tight_layout()
    plt.show()



cleaned_df = cleanData(df)
p15, p30, p60, p120 = personalBest(cleaned_df)
cleaned_df = rolling_wpm(cleaned_df)
cleaned_df = plateau(cleaned_df)


print('Personal best scores in 15 sec mode:')
print(p15[['wpm', 'acc', 'date', 'session']], '\n')

print('Personal best scores in 30 sec mode:')
print(p30[['wpm', 'acc', 'date', 'session']], '\n')

print('Personal best scores in 60 sec mode:')
print(p60[['wpm', 'acc', 'date', 'session']], '\n')

print('Personal best scores in 120 sec mode:')
print(p120[['wpm', 'acc', 'date', 'session']], '\n')

print(f'\nPlateau sessions found: {len(cleaned_df[cleaned_df["is_plateau"] == True])}\n')
print(cleaned_df[cleaned_df['is_plateau'] == True][['session', 'wpm', 'wpm_range', 'mode2']])

show_dashboard(cleaned_df, p15, p30, p60, p120)






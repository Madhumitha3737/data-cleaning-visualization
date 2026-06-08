import pandas as pd
import plotly.express as px
from dash import Dash, dcc, html

# Load cleaned data
df = pd.read_csv('data/cleaned_data.csv')

# Create charts
fig1 = px.histogram(df, x='survived', color='survived',
                    title='Survival Count',
                    labels={'survived': 'Survived'},
                    color_discrete_map={0: 'red', 1: 'green'})

fig2 = px.histogram(df, x='age', nbins=30,
                    title='Age Distribution',
                    color_discrete_sequence=['blue'])

fig3 = px.histogram(df, x='sex', color='survived',
                    title='Survival by Gender',
                    barmode='group')

fig4 = px.imshow(df.corr(numeric_only=True),
                 text_auto=True, color_continuous_scale='RdBu',
                 title='Correlation Heatmap')

# Build Dashboard
app = Dash(__name__)

app.layout = html.Div([
    html.H1("🚢 Titanic Data Dashboard",
            style={'textAlign': 'center', 'color': '#2c3e50'}),

    html.Div([
        dcc.Graph(figure=fig1),
        dcc.Graph(figure=fig2),
    ], style={'display': 'flex', 'flexWrap': 'wrap'}),

    html.Div([
        dcc.Graph(figure=fig3),
        dcc.Graph(figure=fig4),
    ], style={'display': 'flex', 'flexWrap': 'wrap'}),
])

if __name__ == '__main__':
    app.run(debug=True)
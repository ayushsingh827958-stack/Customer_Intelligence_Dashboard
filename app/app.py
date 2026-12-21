{
 "cells": [
  {
   "cell_type": "code",
   "execution_count": 8,
   "id": "35a8f776-a78a-4963-8542-0fdc0b1ea0a7",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "text/html": [
        
       "\n",
       "<div style=\"font-family:Arial;background:#F7F8FC;padding:25px;border-radius:15px;color:#172033\">\n",
       "\n",
       "    <h1 style=\"margin-bottom:5px\">Customer Intelligence</h1>\n",
       "    <p style=\"color:#64748B;margin-top:0\">\n",
       "        Retail Analytics | RFM Segmentation Overview\n",
       "    </p>\n",
       "\n",
       "    <div style=\"display:flex;gap:15px;margin:25px 0\">\n",
       "\n",
       "        <div style=\"background:white;padding:22px;border-radius:12px;flex:1\">\n",
       "            <p style=\"color:#64748B\">Total Customers</p>\n",
       "            <h2>1,362,281</h2>\n",
       "        </div>\n",
       "\n",
       "        <div style=\"background:white;padding:22px;border-radius:12px;flex:1\">\n",
       "            <p style=\"color:#64748B\">Total Revenue</p>\n",
       "            <h2>884,645.97</h2>\n",
       "        </div>\n",
       "\n",
       "        <div style=\"background:white;padding:22px;border-radius:12px;flex:1\">\n",
       "            <p style=\"color:#64748B\">Customer Segments</p>\n",
       "            <h2>7</h2>\n",
       "        </div>\n",
       "\n",
       "        <div style=\"background:white;padding:22px;border-radius:12px;flex:1\">\n",
       "            <p style=\"color:#64748B\">Top Revenue Segment</p>\n",
       "            <h2 style=\"font-size:19px\">champions</h2>\n",
       "        </div>\n",
       "\n",
       "    </div>\n",
       "\n",
       "    <h2>Customer & Revenue Intelligence</h2>\n",
       "    <p style=\"color:#64748B\">\n",
       "        Understand customer composition and revenue contribution.\n",
       "    </p>\n",
       "</div>\n"
      ],
      "text/plain": [
       "<IPython.core.display.HTML object>"
      ]
     },
     "metadata": {},
     "output_type": "display_data"
    },
    {
     "data": {
      "application/vnd.plotly.v1+json": {
       "config": {
        "plotlyServerURL": "https://plot.ly"
       },
       "data": [
        {
         "domain": {
          "x": [
           0,
           0.425
          ],
          "y": [
           0,
           1
          ]
         },
         "hole": 0.65,
         "labels": [
          "at risk",
          "champions",
          "hibernating",
          "highest spending",
          "loyal customers",
          "others",
          "recent customers"
         ],
         "marker": {
          "colors": [
           "#F59E0B",
           "#10B981",
           "#64748B",
           "#64748B",
           "#3B82F6",
           "#F59E0B",
           "#94A3B8"
          ]
         },
         "showlegend": true,
         "textinfo": "percent",
         "type": "pie",
         "values": {
          "bdata": "7YoCAI8RBQD2SwMAmmIAANlFAgC5sAYAy4cAAA==",
          "dtype": "i4"
         }
        },
        {
         "marker": {
          "color": [
           "#94A3B8",
           "#64748B",
           "#64748B",
           "#F59E0B",
           "#F59E0B",
           "#3B82F6",
           "#10B981"
          ]
         },
         "orientation": "h",
         "showlegend": false,
         "text": [
          "0.5%",
          "2.5%",
          "4.3%",
          "5.8%",
          "8.0%",
          "12.9%",
          "66.0%"
         ],
         "textposition": "outside",
         "type": "bar",
         "x": {
          "bdata": "A6SFKpnDsEAtqH1kt9nVQOpgaO/9kuJAHQdd+Mv16EAlnoxDqjrxQD6dUgxP2ftAdpTFPOvTIUE=",
          "dtype": "f8"
         },
         "xaxis": "x",
         "y": [
          "recent customers",
          "hibernating",
          "highest spending",
          "at risk",
          "others",
          "loyal customers",
          "champions"
         ],
         "yaxis": "y"
        }
       ],
       "layout": {
        "annotations": [
         {
          "font": {
           "size": 16
          },
          "showarrow": false,
          "text": "Customer Distribution",
          "x": 0.2125,
          "xanchor": "center",
          "xref": "paper",
          "y": 1,
          "yanchor": "bottom",
          "yref": "paper"
         },
         {
          "font": {
           "size": 16
          },
          "showarrow": false,
          "text": "Revenue Contribution",
          "x": 0.7875,
          "xanchor": "center",
          "xref": "paper",
          "y": 1,
          "yanchor": "bottom",
          "yref": "paper"
         }
        ],
        "font": {
         "color": "#172033",
         "family": "Arial"
        },
        "height": 550,
        "legend": {
         "orientation": "h",
         "y": -0.15
        },
        "margin": {
         "b": 60,
         "l": 40,
         "r": 80,
         "t": 100
        },
        "paper_bgcolor": "#F7F8FC",
        "plot_bgcolor": "#F7F8FC",
        "template": {
         "data": {
          "candlestick": [
           {
            "decreasing": {
             "line": {
              "color": "#000033"
             }
            },
            "increasing": {
             "line": {
              "color": "#000032"
             }
            },
            "type": "candlestick"
           }
          ],
          "contour": [
           {
            "colorscale": [
             [
              0,
              "#000011"
             ],
             [
              0.1111111111111111,
              "#000012"
             ],
             [
              0.2222222222222222,
              "#000013"
             ],
             [
              0.3333333333333333,
              "#000014"
             ],
             [
              0.4444444444444444,
              "#000015"
             ],
             [
              0.5555555555555556,
              "#000016"
             ],
             [
              0.6666666666666666,
              "#000017"
             ],
             [
              0.7777777777777778,
              "#000018"
             ],
             [
              0.8888888888888888,
              "#000019"
             ],
             [
              1,
              "#000020"
             ]
            ],
            "type": "contour"
           }
          ],
          "contourcarpet": [
           {
            "colorscale": [
             [
              0,
              "#000011"
             ],
             [
              0.1111111111111111,
              "#000012"
             ],
             [
              0.2222222222222222,
              "#000013"
             ],
             [
              0.3333333333333333,
              "#000014"
             ],
             [
              0.4444444444444444,
              "#000015"
             ],
             [
              0.5555555555555556,
              "#000016"
             ],
             [
              0.6666666666666666,
              "#000017"
             ],
             [
              0.7777777777777778,
              "#000018"
             ],
             [
              0.8888888888888888,
              "#000019"
             ],
             [
              1,
              "#000020"
             ]
            ],
            "type": "contourcarpet"
           }
          ],
          "heatmap": [
           {
            "colorscale": [
             [
              0,
              "#000011"
             ],
             [
              0.1111111111111111,
              "#000012"
             ],
             [
              0.2222222222222222,
              "#000013"
             ],
             [
              0.3333333333333333,
              "#000014"
             ],
             [
              0.4444444444444444,
              "#000015"
             ],
             [
              0.5555555555555556,
              "#000016"
             ],
             [
              0.6666666666666666,
              "#000017"
             ],
             [
              0.7777777777777778,
              "#000018"
             ],
             [
              0.8888888888888888,
              "#000019"
             ],
             [
              1,
              "#000020"
             ]
            ],
            "type": "heatmap"
           }
          ],
          "histogram2d": [
           {
            "colorscale": [
             [
              0,
              "#000011"
             ],
             [
              0.1111111111111111,
              "#000012"
             ],
             [
              0.2222222222222222,
              "#000013"
             ],
             [
              0.3333333333333333,
              "#000014"
             ],
             [
              0.4444444444444444,
              "#000015"
             ],
             [
              0.5555555555555556,
              "#000016"
             ],
             [
              0.6666666666666666,
              "#000017"
             ],
             [
              0.7777777777777778,
              "#000018"
             ],
             [
              0.8888888888888888,
              "#000019"
             ],
             [
              1,
              "#000020"
             ]
            ],
            "type": "histogram2d"
           }
          ],
          "icicle": [
           {
            "textfont": {
             "color": "white"
            },
            "type": "icicle"
           }
          ],
          "sankey": [
           {
            "textfont": {
             "color": "#000036"
            },
            "type": "sankey"
           }
          ],
          "scatter": [
           {
            "marker": {
             "line": {
              "width": 0
             }
            },
            "type": "scatter"
           }
          ],
          "table": [
           {
            "cells": {
             "fill": {
              "color": "#000038"
             },
             "font": {
              "color": "#000037"
             },
             "line": {
              "color": "#000039"
             }
            },
            "header": {
             "fill": {
              "color": "#000040"
             },
             "font": {
              "color": "#000036"
             },
             "line": {
              "color": "#000039"
             }
            },
            "type": "table"
           }
          ],
          "waterfall": [
           {
            "connector": {
             "line": {
              "color": "#000036",
              "width": 2
             }
            },
            "decreasing": {
             "marker": {
              "color": "#000033"
             }
            },
            "increasing": {
             "marker": {
              "color": "#000032"
             }
            },
            "totals": {
             "marker": {
              "color": "#000034"
             }
            },
            "type": "waterfall"
           }
          ]
         },
         "layout": {
          "coloraxis": {
           "colorscale": [
            [
             0,
             "#000011"
            ],
            [
             0.1111111111111111,
             "#000012"
            ],
            [
             0.2222222222222222,
             "#000013"
            ],
            [
             0.3333333333333333,
             "#000014"
            ],
            [
             0.4444444444444444,
             "#000015"
            ],
            [
             0.5555555555555556,
             "#000016"
            ],
            [
             0.6666666666666666,
             "#000017"
            ],
            [
             0.7777777777777778,
             "#000018"
            ],
            [
             0.8888888888888888,
             "#000019"
            ],
            [
             1,
             "#000020"
            ]
           ]
          },
          "colorscale": {
           "diverging": [
            [
             0,
             "#000021"
            ],
            [
             0.1111111111111111,
             "#000022"
            ],
            [
             0.2222222222222222,
             "#000023"
            ],
            [
             0.3333333333333333,
             "#000024"
            ],
            [
             0.4444444444444444,
             "#000025"
            ],
            [
             0.5555555555555556,
             "#000026"
            ],
            [
             0.6666666666666666,
             "#000027"
            ],
            [
             0.7777777777777778,
             "#000028"
            ],
            [
             0.8888888888888888,
             "#000029"
            ],
            [
             1,
             "#000030"
            ]
           ],
           "sequential": [
            [
             0,
             "#000011"
            ],
            [
             0.1111111111111111,
             "#000012"
            ],
            [
             0.2222222222222222,
             "#000013"
            ],
            [
             0.3333333333333333,
             "#000014"
            ],
            [
             0.4444444444444444,
             "#000015"
            ],
            [
             0.5555555555555556,
             "#000016"
            ],
            [
             0.6666666666666666,
             "#000017"
            ],
            [
             0.7777777777777778,
             "#000018"
            ],
            [
             0.8888888888888888,
             "#000019"
            ],
            [
             1,
             "#000020"
            ]
           ],
           "sequentialminus": [
            [
             0,
             "#000011"
            ],
            [
             0.1111111111111111,
             "#000012"
            ],
            [
             0.2222222222222222,
             "#000013"
            ],
            [
             0.3333333333333333,
             "#000014"
            ],
            [
             0.4444444444444444,
             "#000015"
            ],
            [
             0.5555555555555556,
             "#000016"
            ],
            [
             0.6666666666666666,
             "#000017"
            ],
            [
             0.7777777777777778,
             "#000018"
            ],
            [
             0.8888888888888888,
             "#000019"
            ],
            [
             1,
             "#000020"
            ]
           ]
          },
          "colorway": [
           "#000001",
           "#000002",
           "#000003",
           "#000004",
           "#000005",
           "#000006",
           "#000007",
           "#000008",
           "#000009",
           "#000010"
          ]
         }
        },
        "xaxis": {
         "anchor": "y",
         "domain": [
          0.575,
          1
         ]
        },
        "yaxis": {
         "anchor": "x",
         "domain": [
          0,
          1
         ]
        }
       }
      },
      "image/png": "iVBORw0KGgoAAAANSUhEUgAABEUAAAImCAYAAAC1qzR2AAAQAElEQVR4AeydB3wU19X2n101kJBoQvRuML2bYhsX3Bu2ccHGvSUuMUkcO/H7JU7i2ElcsJPguMS9994LBgymG0yvpleJrobqzrfPwMiL0EoracvszMOPuzNz77nnnvO/C7tz9tw73gNFZYaKGOg9oPeA3gN6D+g9oPeA3gN6D+g9oPeA3gN6D+g94Oj3gO79q4h/eKE/IiACIiACIiACIiACIiACIiACIuAoAnJGBEIjoKBIaJwkJQIiIAIiIAIiIAIiIAIiIAL2JCCrREAE6kxAQZE6o1NHERABERABERABERABERCBaBPQeCIgAiIQTgIKioSTpnSJgAiIgAiIgAiIgAiIQPgISJMIiIAIiECECSgoEmHAUi8CIiACIiACIiACIhAKAcmIgAiIgAiIQPQJKCgSfeYaUQREQAREQAREwO0E5L8IiIAIiIAIiIAtCCgoYotpkBEiIAIiIAIi4FwC8kwEREAEREAEREAE7EpAQRG7zozsEgEREAERiEcCslkEREAEREAEREAERCCOCCgoEkeTJVNFQAREwF4EZI0IiIAIiIAIiIAIiIAIxDcBBUXie/5kvQiIQLQIaBwREAEREAEREAEREAEREAHHEVBQxHFTKodEoP4EpEEEREAEREAEREAEREAEREAE3EBAQRE3zLJ8rI6A2kRABERABERABERABERABERABFxKQEERV028nBUBERABERABERABERABERABERABEbAIODcoYnmoowiIgAiIgAiIgAiIgAiIgAiIgAiIgHMJ1MMzBUXqAU9dRUAEREAEREAEREAEREAEREAERCCaBDRWeAkoKBJentImAiIgAiIgAiIgAiIgAiIgAiIQHgLSIgIRJ6CgSMQRawAREAEREAEREAEREAEREAERqImA2kVABGJBQEGRWFDXmCIgAiIgAiIgAiIgAiLgZgLyXQREQARsQkBBEZtMhMwQAREQAREQAREQARFwJgF5JQIiIAIiYF8CCorYd25kmQiIgAiIgAiIgAjEGwHZKwIiIAIiIAJxRUBBkbiaLhkrAiIgAiIgAiJgHwKyRAREQAREQAREIN4JKCgS7zMo+0VABERABEQgGgQ0hgiIgAiIgAiIgAg4kICCIg6cVLkkAiIgAiJQPwLqLQIiIAIiIAIiIAIi4A4CCoq4Y57lpQiIgAgEI6B6ERABERABERABERABEXAtAQVFXDv1clwE3EhAPouACIiACIiACIiACIiACIjAzwQUFPmZhc5EwFkE5I0IiIAIiIAIiIAIiIAIiIAIiEC1BBQUqRaPGuOFgOwUAREQAREQAREQAREQAREQAREQgdoSUFCktsRiLy8LREAEREAEREAEREAEREAEREAEREAEwkDA5kGRMHgoFSIgAiIgAiIgAiIgAiIgAiIgAiIgAjYnEBvzFBSJDXeNKgIiIAIiIAIiIAIiIAIiIAIi4FYC8ts2BBQUsc1UyBAREAEREAEREAEREAEREAERcB4BeSQCdiagoIidZ0e2iYAIiIAIiIAIiIAIiIAIxBMB2SoCIhBnBBQUibMJk7kiIAIiIAIiIAIiIAIiYA8CskIEREAE4p+AgiLxP4fyQAREQAREQAREQAREINIEpF8EREAERMCRBBQUceS0yikREAEREAEREAERqDsB9RQBERABERABtxBQUMQtMy0/RUAEREAEREAEqiKgOhEQAREQAREQARcTUFDExZMv10VABERABNxGQP6KgAiIgAiIgAiIgAgEElBQJJCGzkVABERABJxDQJ6IgAiIgAiIgAiIgAiIQA0EFBSpAZCaRUAERCAeCMhGERABERABERABERABERCB2hNQUKT2zNRDBEQgtgQ0ugiIgAiIgAiIgAiIgAiIgAiEhYCCImHBKCUiECkC0isCIiACIiACIiACIiACIiACIhApAgqKRIqs9NaegHqIgAiIgAiIgAiIgAiIgAiIgAiIQBQJKCgSRdiBQ+lcBERABERABERABERABERABERABEQgtgSiERSJrYcaXQREQAREQAREQAREQAREQAREQAREIBoE4m4MBUXibspksAiIgAiIgAiIgAiIgAiIgAiIQOwJyAInEFBQxAmzKB9EQAREQAREQAREQAREQAREIJIEpFsEHEpAQRGHTqzcEgEREAEREAEREAEREAERqBsB9RIBEXAPAQVF3DPX8lQEREAEREAEREAEREAEKhPQtQiIgAi4moCCIq6efjkvAiIgAiIgAiIgAm4iIF9FQAREQARE4HACCooczkNXIiACIiACIiACIuAMAvJCBERABERABESgRgIKitSISAIiIAIiIAIiIAJ2JyD7REAEREAEREAERKAuBBQUqQs19REBERABERCB2BHQyCIgAiIgAiIgAiIgAmEioKBImEBKjQiIgAiIQCQISKcIiIAIiIAIiIAIiIAIRI6AgiKRYyvNIiACIlA7ApIWAREQAREQAREQAREQARGIKgEFRaKKW4OJgAhYBHQUAREQAREQAREQAREQAREQgVgTUFAk1jOg8d1AQD6KgAiIgAiIgAiIgAiIgAiIgAjYkICCIjaclPg2SdaLgAiIgAiIgAiIgAiIgAiIgAiIQHwQUFCkPvOkviIgAiIgAiIgAiIgAiIgAiIgAiIgAnFLIOSgSNx6KMNFQAREQAREQAREQAREQAREQAREQARCJuAmQQVF3DTb8lUEREAEREAEREAEREAEREAERCCQgM5dTkBBEZe/AeS+CIiACIiACIiACIiACIiAWwjITxEQgcoEFBSpTETXIiACIiACIiACIiACIiAC8U9AHoiACIhACAQUFAkBkkREQAREQAREQAREQAREwM4EZJsIiIAIiEDdCCgoUjdu6iUCIiACIiACIiACIhAbAhpVBERABERABMJGQEGRsKGUIhEQAREQAREQAREINwHpEwEREAEREAERiCQBBUUiSVe6RUAEREAEREAEQicgSREQAREQAREQARGIMgEFRaIMXMOJgAiIgAiIAAmoiIAIiIAIiIAIiIAIxJ6AgiKxnwNZIAIiIAJOJyD/REAEREAEREAEREAERMCWBBQUseW0yCgREIH4JSDLRUAEREAEREAEREAEREAE4oWAgiLxMlOyUwTsSEA2iYAIiIAIiIAIiIAIiIAIiEAcE1BQJI4nT6ZHl4BGEwEREAEREAEREAEREAEREAERcBYBBUWcNZ/h8kZ6REAEREAEREAEREAEREAEREAERMDxBBQUgePnWA6KgAiIgAiIgAiIgAiIgAiIgAiIgAjgSAQKihzJRDUiIAIiIAIiIAIiIAIiIAIiIAIiEN8EZH1IBBQUCQmThERABERABERABERABERABERABOxKQHaJQF0JKChSV3LqJwIiIAIiIAIiIAIiIAIiIALRJ6ARRUAEwkhAQZEwwpQqERABERABERABERABERCBcBKQLhEQARGILAEFRSLLV9pFQAREQAREQAREQAREIDQCkhIBERABEYg6AQVFoo5cA4qACIiACIiACIiACIiACIiACIiACNiBgIIidpgF2SACIiACIiAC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"
     },
     "metadata": {},
     "output_type": "display_data"
    }
   ],
   "source": [
    "import streamlit as st\n",
    "import duckdb\n",
    "import pandas as pd\n",
    "import plotly.express as px\n",
    "import plotly.graph_objects as go\n",
    "from plotly.subplots import make_subplots\n",
    "from IPython.display import display, HTML\n",
    "\n",
    "# file_path=r\"D:\\fashion_customer_intelligence\\data\\Gold(business metrics)\\gold_customer_rfm.parquet\"\n",
    "con=duckdb.connect()\n",
    "rfm=con.execute(\"\"\"\n",
    "   select * from read_parquet('D:/fashion_customer_intelligence/reports/gold_customer_rfm.parquet');\n",
    "\"\"\").df()\n",
    "\n",
    "SEGMENT_COLORS={\n",
    "    \"champions\":\"#10B981\",\n",
    "    \"loyal customers\":\"#3B82F6\",\n",
    "    \"Potential Loyalists\":\"8B5CF6\",\n",
    "    \"at risk\":\"#F59E0B\",\n",
    "    \"hibernating\":\"#64748B\",\n",
    "    \"highest spending\":\"#64748B\",\n",
    "    \"others\":\"#F59E0B\"\n",
    "}\n",
    "BG=\"#F7F8FC\"\n",
    "TEXT=\"#172033\"\n",
    "\n",
    "total_customers = rfm[\"customer_id\"].nunique()\n",
    "total_revenue = rfm[\"monetary\"].sum()\n",
    "total_segments = rfm[\"customer_segment\"].nunique()\n",
    "\n",
    "# segment summary\n",
    "segment_summary = (\n",
    "    rfm.groupby(\"customer_segment\")\n",
    "    .agg(total_customers=(\"customer_id\", \"nunique\"))\n",
    "    .reset_index()\n",
    ")\n",
    "\n",
    "total_customers = segment_summary[\"total_customers\"].sum()\n",
    "\n",
    "fig1 = go.Figure(go.Pie(\n",
    "    labels=segment_summary[\"customer_segment\"],\n",
    "    values=segment_summary[\"total_customers\"],\n",
    "    hole=0.68,\n",
    "    marker=dict(\n",
    "        colors=[\n",
    "            SEGMENT_COLORS.get(s, \"#94A3B8\")\n",
    "            for s in segment_summary[\"customer_segment\"]\n",
    "        ],\n",
    "        line=dict(color=\"white\", width=3)\n",
    "    ),\n",
    "    textinfo=\"percent\",\n",
    "    hovertemplate=(\n",
    "        \"<b>%{label}</b><br>\"\n",
    "        \"Customers: %{value:,.0f}<br>\"\n",
    "        \"Share: %{percent}<extra></extra>\"\n",
    "    )\n",
    "))\n",
    "\n",
    "fig1.add_annotation(\n",
    "    text=f\"<b>{total_customers:,.0f}</b><br><sup>Customers</sup>\",\n",
    "    x=0.5, y=0.5,\n",
    "    showarrow=False,\n",
    "    font=dict(size=20, color=TEXT)\n",
    ")\n",
    "\n",
    "fig1.update_layout(\n",
    "    title=dict(\n",
    "        text=\"Customer Segment Distribution\",\n",
    "        x=0.02,\n",
    "        font=dict(size=22, color=TEXT)\n",
    "    ),\n",
    "    paper_bgcolor=BG,\n",
    "    plot_bgcolor=BG,\n",
    "    font=dict(family=\"Arial\", color=TEXT),\n",
    "    height=480,\n",
    "    margin=dict(t=80, b=35, l=30, r=30),\n",
    "    legend=dict(orientation=\"h\", y=-0.12)\n",
    ")\n",
    "\n",
    "\n",
    "# reveunue summary \n",
    "revenue_summary = (\n",
    "    rfm.groupby(\"customer_segment\")\n",
    "    .agg(\n",
    "        total_revenue=(\"monetary\", \"sum\"),\n",
    "        total_customers=(\"customer_id\", \"nunique\")\n",
    "    )\n",
    "    .reset_index()\n",
    ")\n",
    "\n",
    "revenue_summary[\"revenue_share\"] = (\n",
    "    revenue_summary[\"total_revenue\"]\n",
    "    / revenue_summary[\"total_revenue\"].sum()\n",
    "    * 100\n",
    ")\n",
    "\n",
    "revenue_summary = revenue_summary.sort_values(\n",
    "    \"total_revenue\", ascending=True\n",
    ")\n",
    "\n",
    "top_segment = (\n",
    "    revenue_summary.sort_values(\"total_revenue\", ascending=False)\n",
    "    .iloc[0][\"customer_segment\"]\n",
    ")\n",
    "fig2 = px.bar(\n",
    "    revenue_summary,\n",
    "    x=\"total_revenue\",\n",
    "    y=\"customer_segment\",\n",
    "    orientation=\"h\",\n",
    "    color=\"customer_segment\",\n",
    "    color_discrete_map=SEGMENT_COLORS,\n",
    "    text=\"revenue_share\",\n",
    "    hover_data={\n",
    "        \"total_customers\": \":,\",\n",
    "        \"total_revenue\": \":,.2f\",\n",
    "        \"revenue_share\": \":.2f\"\n",
    "    }\n",
    ")\n",
    "\n",
    "fig2.update_traces(\n",
    "    texttemplate=\"%{text:.1f}%\",\n",
    "    textposition=\"outside\",\n",
    "    cliponaxis=False\n",
    ")\n",
    "\n",
    "fig2.update_layout(\n",
    "    title=dict(\n",
    "        text=\"Revenue Contribution by Customer Segment\",\n",
    "        x=0.02,\n",
    "        font=dict(size=22, color=TEXT)\n",
    "    ),\n",
    "    xaxis_title=\"Total Revenue\",\n",
    "    yaxis_title=\"\",\n",
    "    paper_bgcolor=BG,\n",
    "    plot_bgcolor=BG,\n",
    "    font=dict(family=\"Arial\", color=TEXT),\n",
    "    height=480,\n",
    "    showlegend=False,\n",
    "    margin=dict(t=80, b=55, l=30, r=80),\n",
    "    xaxis=dict(showgrid=True, gridcolor=\"#E5E7EB\")\n",
    ")\n",
    "# Dashboard heading and KPI cards\n",
    "dashboard_html = f\"\"\"\n",
    "<div style=\"font-family:Arial;background:#F7F8FC;padding:25px;border-radius:15px;color:#172033\">\n",
    "\n",
    "    <h1 style=\"margin-bottom:5px\">Customer Intelligence</h1>\n",
    "    <p style=\"color:#64748B;margin-top:0\">\n",
    "        Retail Analytics | RFM Segmentation Overview\n",
    "    </p>\n",
    "\n",
    "    <div style=\"display:flex;gap:15px;margin:25px 0\">\n",
    "\n",
    "        <div style=\"background:white;padding:22px;border-radius:12px;flex:1\">\n",
    "            <p style=\"color:#64748B\">Total Customers</p>\n",
    "            <h2>{total_customers:,.0f}</h2>\n",
    "        </div>\n",
    "\n",
    "        <div style=\"background:white;padding:22px;border-radius:12px;flex:1\">\n",
    "            <p style=\"color:#64748B\">Total Revenue</p>\n",
    "            <h2>{total_revenue:,.2f}</h2>\n",
    "        </div>\n",
    "\n",
    "        <div style=\"background:white;padding:22px;border-radius:12px;flex:1\">\n",
    "            <p style=\"color:#64748B\">Customer Segments</p>\n",
    "            <h2>{total_segments}</h2>\n",
    "        </div>\n",
    "\n",
    "        <div style=\"background:white;padding:22px;border-radius:12px;flex:1\">\n",
    "            <p style=\"color:#64748B\">Top Revenue Segment</p>\n",
    "            <h2 style=\"font-size:19px\">{top_segment}</h2>\n",
    "        </div>\n",
    "\n",
    "    </div>\n",
    "\n",
    "    <h2>Customer & Revenue Intelligence</h2>\n",
    "    <p style=\"color:#64748B\">\n",
    "        Understand customer composition and revenue contribution.\n",
    "    </p>\n",
    "</div>\n",
    "\"\"\"\n",
    "\n",
    "display(HTML(dashboard_html))\n",
    "\n",
    "# Display both charts side by side\n",
    "from IPython.display import display\n",
    "from plotly.subplots import make_subplots\n",
    "\n",
    "fig = make_subplots(\n",
    "    rows=1,\n",
    "    cols=2,\n",
    "    specs=[[{\"type\": \"domain\"}, {\"type\": \"bar\"}]],\n",
    "    subplot_titles=(\n",
    "        \"Customer Distribution\",\n",
    "        \"Revenue Contribution\"\n",
    "    ),\n",
    "    horizontal_spacing=0.15\n",
    ")\n",
    "\n",
    "# Donut chart\n",
    "fig.add_trace(\n",
    "    go.Pie(\n",
    "        labels=segment_summary[\"customer_segment\"],\n",
    "        values=segment_summary[\"total_customers\"],\n",
    "        hole=0.65,\n",
    "        marker=dict(\n",
    "            colors=[\n",
    "                SEGMENT_COLORS.get(s, \"#94A3B8\")\n",
    "                for s in segment_summary[\"customer_segment\"]\n",
    "            ]\n",
    "        ),\n",
    "        textinfo=\"percent\",\n",
    "        showlegend=True\n",
    "    ),\n",
    "    row=1, col=1\n",
    ")\n",
    "\n",
    "# Revenue chart\n",
    "fig.add_trace(\n",
    "    go.Bar(\n",
    "        x=revenue_summary[\"total_revenue\"],\n",
    "        y=revenue_summary[\"customer_segment\"],\n",
    "        orientation=\"h\",\n",
    "        marker_color=[\n",
    "            SEGMENT_COLORS.get(s, \"#94A3B8\")\n",
    "            for s in revenue_summary[\"customer_segment\"]\n",
    "        ],\n",
    "        text=revenue_summary[\"revenue_share\"].map(\n",
    "            lambda x: f\"{x:.1f}%\"\n",
    "        ),\n",
    "        textposition=\"outside\",\n",
    "        showlegend=False\n",
    "    ),\n",
    "    row=1, col=2\n",
    ")\n",
    "\n",
    "fig.update_layout(\n",
    "    height=550,\n",
    "    paper_bgcolor=\"#F7F8FC\",\n",
    "    plot_bgcolor=\"#F7F8FC\",\n",
    "    font=dict(family=\"Arial\", color=\"#172033\"),\n",
    "    margin=dict(t=100, b=60, l=40, r=80),\n",
    "    legend=dict(orientation=\"h\", y=-0.15)\n",
    ")\n",
    "\n",
    "fig.show()"
   ]
  }
 ],
 "metadata": {
  "kernelspec": {
   "display_name": "Python (Anaconda D)",
   "language": "python",
   "name": "anaconda-d"
  },
  "language_info": {
   "codemirror_mode": {
    "name": "ipython",
    "version": 3
   },
   "file_extension": ".py",
   "mimetype": "text/x-python",
   "name": "python",
   "nbconvert_exporter": "python",
   "pygments_lexer": "ipython3",
   "version": "3.14.6"
  }
 },
 "nbformat": 4,
 "nbformat_minor": 5
}

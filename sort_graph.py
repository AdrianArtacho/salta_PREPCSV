""" sort_graph.py
    This script generates a bar graph based on sorting     
    https://www.geeksforgeeks.org/bar-plot-in-matplotlib/
"""
import pandas as pd
from matplotlib import pyplot as plt

def main(*args):
    """
    feature_labels, 
    graph_text, 
    file_stem, 
    max_value, min_value
    """
    # print(args)
    
    label_list = args[0]
    print("len is", len(label_list))

    labels = []
    values = []
    data = []
    for line in label_list:
        # print("line", line)
        line_splitted = line.split(' ')
        numeric_part = float(line_splitted[-1])
        # print("numeric_part", numeric_part)
        values.append(numeric_part)
        alpha_part = ' '.join(line_splitted[:-1])
        # print("alpha_part", alpha_part)
        labels.append(alpha_part)
        data.append([alpha_part, numeric_part])

    # print(labels, '\n')
    # print(values, '\n')
    # print(data, '\n')
    # df = pd.DataFrame()
    df = pd.DataFrame(data, columns=['Labels', 'Values'])
    print(df.head(5))


    # quit()
    
    # Read CSV into pandas
    # data = pd.read_csv(r"cars.csv")
    # data.head()
    # df = pd.DataFrame(data)
    
    name = df['Labels']
    # name = df['Labels'].head(12)
    price = df['Values']
    # price = df['Values'].head(12)
    
    # Figure Size
    fig, ax = plt.subplots(figsize =(16, 9))
    
    # Horizontal Bar Plot
    ax.barh(name, price)
    
    # Remove axes splines
    for s in ['top', 'bottom', 'left', 'right']:
        ax.spines[s].set_visible(False)
    
    # Remove x, y Ticks
    ax.xaxis.set_ticks_position('none')
    ax.yaxis.set_ticks_position('none')
    
    # Add padding between axes and labels
    ax.xaxis.set_tick_params(pad = 5)
    ax.yaxis.set_tick_params(pad = 10)
    
    # Add x, y gridlines
    # ax.grid(b = True, color ='grey',
    #         linestyle ='-.', linewidth = 0.5,
    #         alpha = 0.2)
    
    # Show top values
    ax.invert_yaxis()
    
    # Add annotation to bars
    for i in ax.patches:
        plt.text(i.get_width()+0.2, i.get_y()+0.5,
                str(round((i.get_width()), 2)),
                fontsize = 10, fontweight ='bold',
                color ='grey')
    
    # Add Plot Title
    ax.set_title(args[1],
                loc ='left', )
    
    # Add Text watermark
    fig.text(0.9, 0.15, 'Artacho 2023', fontsize = 12,
            color ='grey', ha ='right', va ='bottom',
            alpha = 0.7)
    
    # Show Plot
    # plt.show()
    filepath = 'OUTPUT/'+args[2]+'.png'
    plt.savefig(filepath)
    print("Graph saved as:", filepath)
    return

if __name__ == '__main__':
    # main(sys.argv)
    main()
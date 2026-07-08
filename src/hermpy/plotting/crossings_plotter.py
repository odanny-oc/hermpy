import numpy as np
from hermpy.data.crossings import parse_crossing_list


def plot_crossings(t_start, t_end, ax):
    crossing_list = parse_crossing_list()
    crossing_time = crossing_list["UTC"]
    mask = (crossing_time >= t_start) & (crossing_time <= t_end)
    crossing_list = crossing_list[mask]

    mask_dict = {
                "BS_OUT":{"mask": crossing_list["Label"] == "BS_OUT", "color":'yellow'},
                "BS_IN" :{ "mask": crossing_list["Label"] == "BS_IN", "color": 'red'},
                "MP_OUT":{ "mask": crossing_list["Label"] == "MP_OUT","color": 'purple'},
                "MP_IN" :{ "mask": crossing_list["Label"] == "MP_IN", "color": 'blue'},
                "UNPHYSICAL (SW - MSp)" :{ "mask": crossing_list["Label"] == "UNPHYSICAL (SW -> MSp)" , "color": 'gray'},
                "UNPHYSICAL (MSp - SW)" :{ "mask": crossing_list["Label"] == "UNPHYSICAL (MSp -> SW)" , "color": 'brown'},
                    }

    if not isinstance(ax, np.ndarray):
        ax = [ax]


    for ax in ax:
        for mask in mask_dict:
            ax.vlines(crossing_list["UTC"][mask_dict[mask]["mask"]].to_datetime(), ymin=0, ymax=1, transform=ax.get_xaxis_transform(), color= mask_dict[mask]["color"], label = mask, ls='--')


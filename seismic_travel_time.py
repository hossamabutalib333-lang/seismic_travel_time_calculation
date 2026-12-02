#Calculate the total seismic travel time if seicmic wave traveling through 4 layers
layers=int(input("How many layers do you have "))
total_travel_time=0
layer=1
while layer <=layers:
    thikness=int(input(f"enter thikness value for layer {layer}"))
    velocity=int(input(f"enter velocity value for layer {layer}"))
    Travel_time=2*thikness/velocity
    total_travel_time+=Travel_time
    layer+=1
    print(f"total travel time is,{total_travel_time} seconds")

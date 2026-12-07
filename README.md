Incredibly boring code with barebones minimum algorithimic logic to for a linear regression of Seoul's PM10 prediction. Wanted to incorporate Forest regression as well but I just couldn't figure out how to so I did this instead since I that's all I could do.

Super simple code, takes data from https://data.seoul.go.kr/dataList/OA-2218/A/1/datasetView.do for their data on Seoul's Air Pollution thingy, specifically taking Nowon's data because the entire thing is like, 180,000 data long.

The results are, as expected, linear, pretty boring, but with a MAE of 12.02, RMSE of 16.46, and a R^2 of 0.43, it has some abhorrent stats as given by it's unflexible nature, missing major pollution spikes and in general being pretty unreliable. It predicts "average" days well, but any outliers will absolutely make this thing feel the pain of being a simple and bad code.

It is regreattable I couldn't use Forest Regression since using Forest would've been fun given it's random and branching nature possibly giving better results but meh.
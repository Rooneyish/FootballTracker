from SoccerNet.Downloader import SoccerNetDownloader

mySoccerNetDownloader=SoccerNetDownloader(LocalDirectory="data/SoccerNet")

mySoccerNetDownloader.downloadDataTask(task="tracking-2023", split=["train", "test", "challenge"])
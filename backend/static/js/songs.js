let All_song = [
    {
        name: "Tchaikovsky - The Seasons",
        path: "/static/music/1.mp3",
        img: "/static/images/1.jpg",
        singer: "GregorQuendel"
      },
      {
        name: "Nature Ambience",
        path: "/static/music/2.mp3",
        img: "/static/images/2.jpg",
        singer: "INNORECORDS"
      },
    {
      name: "Piano Music",
      path: "static/music/3.mp3",
      img: "/static/images/3.jpg",
      singer: "Migfus20"
    },
    {
      name: "Soft Hip Hop",
      path: "static/music/4.mp3",
      img: "/static/images/4.jpg",
      singer: "shortiefoeva2"
    },
    {
      name: "Jazz",
      path: "static/music/5.wav",
      img: "/static/images/5.jpg",
      singer: "kevp888"
    },
    {
     name: "Ransom (ft. Mary Sweet)",
     path: "static/music/6.mp3",
     img: "/static/images/6.jpg",
     singer: "Jade Key"
    }
 ];
 
 
 let tracks = document.querySelector('.tracks');
 
 for (let i = 0; i < All_song.length; i++) {
 
   let Html = ` <div class="song">
       <div class="img">
       <img src="${All_song[i].img}"/>
       </div>
       <div class="more">
       <audio src="${All_song[i].path}" id="music"></audio>
       <div class="song_info">
          <p id="title">${All_song[i].name}</p>
          <p>${All_song[i].singer}</p>
       </div>
       <button id="play_btn"><i class="fa fa-angle-right" aria-hidden="true"></i></button>
       </div>
     </div>`;
 
   tracks.insertAdjacentHTML("beforeend", Html);
 };
 
 

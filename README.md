# Pictures for gallery links

When someone shares a link to one of the galleries on www.gregorydiamondphotography.com, the message shows a picture from that gallery. This repository picks it: a new one for each gallery every day.

- **Today's pictures:** https://stinkmoon.github.io/gallery-link-pictures/ (their date is in [day.txt](https://stinkmoon.github.io/gallery-link-pictures/day.txt))
- **When:** once a day. GitHub can start a scheduled job hours late, or drop it, so it tries six times: at 8:23, 9:23, 11:23, 13:23, 15:23 and 18:23 UTC. In New York that is from 3:23 AM to 1:23 PM, an hour later in summer. A try stops at once when that day's pictures are already up.
- **How:** `.github/workflows/daily.yml` runs `list.mjs`, which reads the list of pictures from the live site's own files, and `pick.py`, which picks and saves one per gallery. Each gallery is shuffled and gone through once before any picture comes back. New pictures on the site are included without a change here. Pictures are never cropped or enlarged; upright and small ones stand on white.
- **Who uses it:** each gallery page in liveBooks has an HTML block with one line, such as `<meta property="og:image" content="https://stinkmoon.github.io/gallery-link-pictures/kobe.jpg">`.
- **To leave a picture out:** add a line to `leave-out.txt`.
- **To pick again now:** Actions, "A new picture for each gallery link", Run workflow. It goes by the UTC date: on the same date it picks the same pictures, and after 7 PM in New York (8 PM in summer) it already picks the next day's.
- **The front page** always shows `fixed/front-page.jpg`.

If the job stops, the last pictures stay. The site itself is in [Website-rebuild](https://github.com/stinkmoon/Website-rebuild) and doesn't depend on this.

Never rename this repository or make it private: the links would lose their pictures. Keep every note here fit for the public. Greg decides what changes.

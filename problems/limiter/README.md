# Rate Limiter

Medium · three parts · [all problems](../../README.md#question-list)

One user sent thousands of requests, and the website stopped answering everyone. Direct your agent to find out why and fix it.

- Every user can make 10 requests in any 60 seconds.
- Requests of one user should never use up those of another.
- A request that was refused doesn’t count.

For example:

- Ana’s 11th request in a minute → False
- Ben’s first request in that minute → True

```bash
python3 practice.py start limiter
```

In an interview, you'd only see each part after finishing the one before. Try it that way first.

<details>
<summary>Part 2: Say how long to wait</summary>

Apps keep trying because they don’t know when they can come back. Add wait(user), which returns the seconds until the user’s next request is allowed.

- Return 0 when a request is allowed now. Asking how long to wait doesn’t count as a request.
- Some requests are more work. allow(user, cost) and wait(user, cost) take a cost, and a request with cost 5 counts as five.
- Return None when a request can never be allowed.

For example:

- wait("ana") 20 seconds after ten requests at once → 40
- wait("ana", 11) → None

</details>

<details>
<summary>Part 3: Run on several servers</summary>

The website now runs on several servers, so users get 10 requests on each of them. Count requests in the new file store.py, which all servers share.

- Two servers often handle requests of the same user at the same moment.
- The store sometimes raises Unavailable. The website has to keep working then.
- While the store is away, one user still shouldn’t be able to slow down a server for everyone.

For example:

- five requests on one server and six on another → the last one gets False
- Ana’s first request while the store is away → True

</details>

<details>
<summary>What an interviewer might ask you afterwards</summary>

- Two servers see the same user at the same moment. Show me why your limit still holds.
- The shared store goes down. Do you let people in or keep them out, and why?
- What did your first instruction to the agent leave out?

</details>

[Starting code](1) · [Hidden tests](hidden_tests.py) · [Solution](solution)

Is something wrong or unfair here? [Tell us.](https://github.com/scottgriffinm/agentic-75/issues/new/choose)

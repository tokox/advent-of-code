#include <iostream>
#include <vector>
#include <algorithm>
using namespace std;

int main()
{
	vector<int> nl, nr;
	int a, b;
	for (int i = 0; cin >> a >> b; i++)
	{
		nl.push_back(a);
		nr.push_back(b);
	}
	sort(nl.begin(), nl.end());
	sort(nr.begin(), nr.end());

	int d = 0;
	for (int i = 0; i < nl.size(); i++)
	{
		d += abs(nl[i] - nr[i]);
	}

	cout << d << endl;

	return 0;
}

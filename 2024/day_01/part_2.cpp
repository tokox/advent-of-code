#include <iostream>
#include <vector>
#include <algorithm>
#include <unordered_map>
using namespace std;

int main()
{
	vector<int> nl;
	unordered_map<int, int> nr;
	int a, b;
	for (int i = 0; cin >> a >> b; i++)
	{
		nl.push_back(a);
		nr[b]++;
	}

	int d = 0;

	for (auto& e : nl)
	{
		d += e * nr[e];
	}

	cout << d << endl;

	return 0;
}
